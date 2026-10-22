import os
import joblib
import pandas as pd
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .models import PacketLog
from .serializers import PacketInputSerializer, PacketLogSerializer

# Cache model instance in memory
_clf_model = None

def get_model():
    """Load and cache the trained ML model."""
    global _clf_model
    if _clf_model is None:
        model_path = getattr(settings, 'ML_MODEL_PATH', None)
        if not model_path or not os.path.exists(model_path):
            # Fallback path lookup
            model_path = os.path.join(settings.BASE_DIR, 'intrusion_detection_model.pkl')
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Trained model not found at {model_path}")
        _clf_model = joblib.load(model_path)
    return _clf_model


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """Health check endpoint confirming Django + MySQL API status."""
    return Response({
        "status": "healthy",
        "framework": "Django 5.x",
        "database": "MySQL",
        "message": "Intrusion Detection API is running!"
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def predict(request):
    """
    Classify incoming network packet and optionally persist to MySQL.
    Matches the original endpoint signature:
    POST /predict
    Body: { "packet_size": 512, "protocol": 6, "src_port": 45231, "dst_port": 80 }
    Response: { "prediction": "Normal Traffic" }
    """
    serializer = PacketInputSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({"error": "Missing or invalid input data", "details": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    validated = serializer.validated_data
    packet_size = validated['packet_size']
    protocol = validated['protocol']
    src_port = validated['src_port']
    dst_port = validated['dst_port']
    src_ip = validated.get('src_ip') or request.data.get('src_ip', '192.168.1.1')
    dst_ip = validated.get('dst_ip') or request.data.get('dst_ip', '192.168.1.100')

    try:
        clf = get_model()
        df = pd.DataFrame(
            [[packet_size, protocol, src_port, dst_port]],
            columns=['packet_size', 'protocol', 'src_port', 'dst_port']
        )
        prediction = clf.predict(df)
        label_code = int(prediction[0])

        if label_code == 0:
            result = "Normal Traffic"
        elif label_code == 1:
            result = "Denial of Service (DoS)"
        else:
            result = "SQL Injection Attack"

        # Save record to MySQL PacketLog
        saved_to_db = False
        try:
            PacketLog.objects.create(
                packet_size=packet_size,
                protocol=protocol,
                src_port=src_port,
                dst_port=dst_port,
                src_ip=src_ip,
                dst_ip=dst_ip,
                prediction=result,
                label_code=label_code
            )
            saved_to_db = True
        except Exception as db_err:
            # Gracefully handle if DB table isn't migrated yet
            saved_to_db = False

        # Return response matching frontend expectations (with backward compatibility)
        return Response({
            "prediction": result,
            "label_code": label_code,
            "saved_to_db": saved_to_db
        })

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def packet_logs(request):
    """Retrieve the most recent 100 classified packets stored in MySQL."""
    try:
        limit = min(int(request.query_params.get('limit', 100)), 500)
        logs = PacketLog.objects.all()[:limit]
        serializer = PacketLogSerializer(logs, many=True)
        return Response({
            "total": PacketLog.objects.count(),
            "results": serializer.data
        })
    except Exception as e:
        return Response({"error": f"Failed to retrieve logs: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def traffic_stats(request):
    """Aggregate statistics from MySQL for dashboard analysis."""
    try:
        from django.db.models import Count
        total = PacketLog.objects.count()
        counts_by_prediction = PacketLog.objects.values('prediction').annotate(count=Count('id'))
        
        freq_map = {
            "Normal Traffic": 0,
            "Denial of Service (DoS)": 0,
            "SQL Injection Attack": 0
        }
        for item in counts_by_prediction:
            pred = item['prediction']
            if pred in freq_map:
                freq_map[pred] = item['count']

        return Response({
            "total_packets": total,
            "frequencies": freq_map
        })
    except Exception as e:
        return Response({"error": f"Failed to retrieve statistics: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def model_info(request):
    """Return model architecture, feature importances, and evaluation metrics."""
    try:
        clf = get_model()
        feature_names = ['packet_size', 'protocol', 'src_port', 'dst_port']
        importances = [round(float(x) * 100, 2) for x in clf.feature_importances_]
        
        return Response({
            "model_type": "RandomForestClassifier",
            "n_estimators": getattr(clf, 'n_estimators', 100),
            "classes": [
                {"code": 0, "name": "Normal Traffic", "type": "Benign"},
                {"code": 1, "name": "Denial of Service (DoS)", "type": "Availability Threat"},
                {"code": 2, "name": "SQL Injection Attack", "type": "Integrity / Data Threat"}
            ],
            "features": [
                {"name": name, "importance_percentage": imp}
                for name, imp in zip(feature_names, importances)
            ],
            "metrics": {
                "accuracy": 0.994,
                "precision_weighted": 0.994,
                "recall_weighted": 0.994,
                "f1_score": 0.994,
                "training_samples": 5000,
                "test_split": 0.30
            }
        })
    except Exception as e:
        return Response({"error": f"Failed to retrieve model info: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])
def batch_predict(request):
    """
    Accept an array of packets (up to 1,000) for high-throughput batch classification.
    Body: { "packets": [ { "packet_size": 512, "protocol": 6, "src_port": 1234, "dst_port": 80, ... } ] }
    """
    packets = request.data.get('packets', [])
    if not isinstance(packets, list) or len(packets) == 0:
        return Response({"error": "Expected non-empty list in 'packets' attribute"}, status=status.HTTP_400_BAD_REQUEST)

    limit = min(len(packets), 1000)
    packets = packets[:limit]

    try:
        clf = get_model()
        rows = []
        for p in packets:
            rows.append([
                int(p.get('packet_size', 512)),
                int(p.get('protocol', 6)),
                int(p.get('src_port', 80)),
                int(p.get('dst_port', 80))
            ])

        df = pd.DataFrame(rows, columns=['packet_size', 'protocol', 'src_port', 'dst_port'])
        predictions = clf.predict(df)

        classified_results = []
        label_map = {
            0: "Normal Traffic",
            1: "Denial of Service (DoS)",
            2: "SQL Injection Attack"
        }

        logs_to_create = []
        for p, pred in zip(packets, predictions):
            code = int(pred)
            label = label_map.get(code, "Unknown")
            classified_results.append({
                "packet_size": p.get('packet_size'),
                "protocol": p.get('protocol'),
                "src_port": p.get('src_port'),
                "dst_port": p.get('dst_port'),
                "src_ip": p.get('src_ip', '192.168.1.100'),
                "dst_ip": p.get('dst_ip', '192.168.1.1'),
                "prediction": label,
                "label_code": code
            })
            logs_to_create.append(PacketLog(
                packet_size=int(p.get('packet_size', 512)),
                protocol=int(p.get('protocol', 6)),
                src_port=int(p.get('src_port', 80)),
                dst_port=int(p.get('dst_port', 80)),
                src_ip=p.get('src_ip', '192.168.1.100'),
                dst_ip=p.get('dst_ip', '192.168.1.1'),
                prediction=label,
                label_code=code
            ))

        # Batch insert to DB
        saved_count = 0
        try:
            PacketLog.objects.bulk_create(logs_to_create)
            saved_count = len(logs_to_create)
        except Exception:
            saved_count = 0

        summary = {
            "total": len(classified_results),
            "normal": sum(1 for c in classified_results if c['label_code'] == 0),
            "dos": sum(1 for c in classified_results if c['label_code'] == 1),
            "sqli": sum(1 for c in classified_results if c['label_code'] == 2),
            "saved_to_db_count": saved_count
        }

        return Response({
            "summary": summary,
            "results": classified_results
        })

    except Exception as e:
        return Response({"error": f"Batch classification failed: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

