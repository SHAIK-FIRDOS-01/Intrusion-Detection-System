from rest_framework import serializers
from .models import PacketLog

class PacketInputSerializer(serializers.Serializer):
    packet_size = serializers.IntegerField(required=True, min_value=1)
    protocol = serializers.IntegerField(required=True)
    src_port = serializers.IntegerField(required=True, min_value=0, max_value=65535)
    dst_port = serializers.IntegerField(required=True, min_value=0, max_value=65535)
    src_ip = serializers.CharField(required=False, allow_blank=True, max_length=45)
    dst_ip = serializers.CharField(required=False, allow_blank=True, max_length=45)

class PacketLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = PacketLog
        fields = [
            'id',
            'timestamp',
            'packet_size',
            'protocol',
            'src_port',
            'dst_port',
            'src_ip',
            'dst_ip',
            'prediction',
            'label_code',
        ]
