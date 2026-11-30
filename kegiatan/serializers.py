from rest_framework import serializers
from .models import Kegiatan, HariLibur, Kehadiran

class KegiatanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kegiatan
        fields = ['id', 'tanggal', 'lokasi', 'kegiatan', 'penyerta', 'kategori', 'sub_kategori', 'is_auto_generated', 'source']

class HariLiburSerializer(serializers.ModelSerializer):
    class Meta:
        model = HariLibur
        fields = ['id', 'tanggal', 'keterangan', 'jenis']

class KehadiranSerializer(serializers.ModelSerializer):
    tanggal = serializers.DateField(source='kegiatan.tanggal', read_only=True)
    nama_kegiatan = serializers.CharField(source='kegiatan.kegiatan', read_only=True)
    lokasi = serializers.CharField(source='kegiatan.lokasi', read_only=True)

    class Meta:
        model = Kehadiran
        fields = ['id', 'kegiatan', 'nama_pegawai', 'status', 'catatan', 'updated_at', 'tanggal', 'nama_kegiatan', 'lokasi']