from django.db import models

class Kegiatan(models.Model):
    KATEGORI_CHOICES = [
        ('luar_gedung', 'Luar Gedung'),
        ('dalam_gedung', 'Dalam Gedung'),
    ]
    
    SUB_KATEGORI_CHOICES = [
        ('posyandu', 'Posyandu'),
        ('bok', 'BOK'),
        ('sekolah', 'Sekolah'),
        ('kunjungan_lapangan', 'Kunjungan Lapangan'),
        ('inspeksi', 'Inspeksi Kesehatan'),
        ('rapat', 'Rapat'),
        ('lainnya', 'Lainnya'),
    ]
    
    SOURCE_CHOICES = [
        ('google_sheet', 'Google Sheet'),
        ('manual', 'Input Manual'),
        ('randomize', 'Randomize'),
    ]
    
    tanggal = models.DateField()
    lokasi = models.CharField(max_length=200)
    kegiatan = models.CharField(max_length=200)
    penyerta = models.TextField()
    kategori = models.CharField(max_length=15, choices=KATEGORI_CHOICES, default='luar_gedung')
    sub_kategori = models.CharField(max_length=20, choices=SUB_KATEGORI_CHOICES, default='lainnya', blank=True)
    
    # Field untuk track sumber data
    is_auto_generated = models.BooleanField(default=False)
    source = models.CharField(max_length=15, choices=SOURCE_CHOICES, default='manual')

    def __str__(self):
        return f"{self.tanggal} - {self.kegiatan}"


class HariLibur(models.Model):
    JENIS_CHOICES = [
        ('nasional', 'Hari Libur Nasional'),
        ('cuti_bersama', 'Cuti Bersama'),
        ('custom', 'Custom'),
    ]
    
    tanggal = models.DateField(unique=True)
    keterangan = models.CharField(max_length=200)
    jenis = models.CharField(max_length=15, choices=JENIS_CHOICES, default='nasional')

    def __str__(self):
        return f"{self.tanggal} - {self.keterangan}"


class Kehadiran(models.Model):
    STATUS_CHOICES = [
        ('hadir', 'Hadir'),
        ('tidak_hadir', 'Tidak Hadir'),
    ]

    kegiatan = models.ForeignKey(Kegiatan, on_delete=models.CASCADE, related_name='kehadiran_list')
    nama_pegawai = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='hadir')
    catatan = models.TextField(blank=True, default='')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('kegiatan', 'nama_pegawai')

    def __str__(self):
        return f"{self.nama_pegawai} - {self.kegiatan} ({self.status})"