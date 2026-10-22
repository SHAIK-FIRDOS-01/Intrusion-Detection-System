from django.db import models

class PacketLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    packet_size = models.IntegerField(help_text="Packet size in bytes")
    protocol = models.IntegerField(help_text="Network protocol number (e.g. 6=TCP, 17=UDP)")
    src_port = models.IntegerField(help_text="Source port number")
    dst_port = models.IntegerField(help_text="Destination port number")
    src_ip = models.CharField(max_length=45, blank=True, null=True, help_text="Source IP address")
    dst_ip = models.CharField(max_length=45, blank=True, null=True, help_text="Destination IP address")
    prediction = models.CharField(max_length=100, help_text="Classification label")
    label_code = models.IntegerField(default=0, help_text="Numeric label: 0=Normal, 1=DoS, 2=SQLi")

    class Meta:
        db_table = 'packet_logs'
        ordering = ['-timestamp']
        verbose_name = 'Packet Log'
        verbose_name_plural = 'Packet Logs'

    def __str__(self):
        return f"[{self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}] {self.src_ip}:{self.src_port} -> {self.dst_ip}:{self.dst_port} ({self.prediction})"
