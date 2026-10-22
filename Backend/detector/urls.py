from django.urls import path
from .views import health_check, predict, packet_logs, traffic_stats, model_info, batch_predict

urlpatterns = [
    # Health check
    path('', health_check, name='health_check'),
    path('api/', health_check, name='api_health_check'),

    # Prediction endpoints
    path('predict', predict, name='predict_no_slash'),
    path('predict/', predict, name='predict_slash'),
    path('api/predict/', predict, name='api_predict'),
    path('api/predict/batch/', batch_predict, name='api_batch_predict'),

    # Model metadata and Explainable AI
    path('api/model-info/', model_info, name='model_info'),

    # MySQL database log and analytics endpoints
    path('api/logs/', packet_logs, name='packet_logs'),
    path('api/stats/', traffic_stats, name='traffic_stats'),
]
