from django.contrib import admin
from .models import PacketLog

@admin.register(PacketLog)
class PacketLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'timestamp', 'prediction', 'protocol', 'packet_size', 'src_ip', 'src_port', 'dst_ip', 'dst_port')
    list_filter = ('prediction', 'protocol', 'timestamp')
    search_fields = ('src_ip', 'dst_ip', 'src_port', 'dst_port', 'prediction')
    ordering = ('-timestamp',)
    readonly_fields = ('timestamp',)
