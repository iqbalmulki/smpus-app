from datetime import date
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.test import TestCase
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from kegiatan.models import HariLibur, Kegiatan, Kehadiran
from kegiatan.serializers import KehadiranSerializer
from kegiatan.utils import capitalisasi_judul


class UtilitasDanModelTest(TestCase):
    def setUp(self):
        self.kegiatan = Kegiatan.objects.create(
            tanggal=date(2026, 12, 10),
            lokasi="Posyandu Melati",
            kegiatan="Kunjungan Lapangan Posyandu",
            penyerta="dr. Andi; Sinta, S.Kep",
            kategori="luar_gedung",
            sub_kategori="posyandu",
            source="manual",
        )

    def test_ut01_capitalisasi_judul(self):
        hasil = capitalisasi_judul("kunjungan ke sdn 1 dan posyandu melati")
        self.assertIn("SDN", hasil)
        self.assertIn("Posyandu", hasil)

    def test_ut02_simpan_model_kegiatan(self):
        self.assertEqual(Kegiatan.objects.count(), 1)
        self.assertEqual(self.kegiatan.kategori, "luar_gedung")
        self.assertEqual(self.kegiatan.source, "manual")

    def test_ut03_hari_libur_tanggal_unik(self):
        HariLibur.objects.create(
            tanggal=date(2026, 8, 17),
            keterangan="Hari Kemerdekaan RI",
            jenis="nasional",
        )
        with self.assertRaises(IntegrityError):
            HariLibur.objects.create(
                tanggal=date(2026, 8, 17),
                keterangan="Duplikat Tanggal",
                jenis="custom",
            )

    def test_ut04_kehadiran_unique_together(self):
        Kehadiran.objects.create(
            kegiatan=self.kegiatan,
            nama_pegawai="dr. Andi",
            status="hadir",
            catatan="Tepat waktu",
        )
        with self.assertRaises(IntegrityError):
            Kehadiran.objects.create(
                kegiatan=self.kegiatan,
                nama_pegawai="dr. Andi",
                status="tidak_hadir",
            )

    def test_ut05_cascade_delete_kehadiran(self):
        Kehadiran.objects.create(
            kegiatan=self.kegiatan,
            nama_pegawai="dr. Andi",
            status="hadir",
        )
        self.kegiatan.delete()
        self.assertEqual(Kehadiran.objects.count(), 0)

    def test_ut06_kehadiran_serializer_field_turunan(self):
        kehadiran = Kehadiran.objects.create(
            kegiatan=self.kegiatan,
            nama_pegawai="dr. Andi",
            status="hadir",
            catatan="Hadir penuh",
        )
        data = KehadiranSerializer(kehadiran).data
        self.assertEqual(data["nama_kegiatan"], self.kegiatan.kegiatan)
        self.assertEqual(data["lokasi"], self.kegiatan.lokasi)
        self.assertEqual(str(data["tanggal"]), str(self.kegiatan.tanggal))


class KeamananAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = User.objects.create_user(
            username="admin_test",
            password="PasswordKuat123!",
            is_staff=True,
        )
        self.token = Token.objects.create(user=self.admin)

    def test_sec01_endpoint_admin_tanpa_token_ditolak(self):
        response = self.client.get("/api/kehadiran-rekap/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_sec01_endpoint_admin_dengan_token_diizinkan(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        response = self.client.get("/api/kehadiran-rekap/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_sec02_logout_mencabut_token(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        logout_res = self.client.post("/api/logout/")
        self.assertEqual(logout_res.status_code, status.HTTP_200_OK)

        verify_res = self.client.get("/api/verify-token/")
        self.assertEqual(verify_res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_it01_endpoint_publik_dapat_diakses_tanpa_token(self):
        response = self.client.get("/api/jadwal-terdekat/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)