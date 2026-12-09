from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from .models import Pinjam, StatusPinjam


class PinjamTest(TestCase):
    def setUp(self):
        User = get_user_model()

        self.pemilik = User.objects.create_user(
            username="pemilik_test",
            password="test12345"
        )

        self.peminjam = User.objects.create_user(
            username="peminjam_test",
            password="test12345"
        )

        self.pinjam = Pinjam.objects.create(
            user=self.pemilik,
            judul="Barang Testing",
            detail="Postingan untuk testing",
            kontak="081234567890",
            jenis="tawaran",
            status=StatusPinjam.OPEN,
            expires_at=timezone.now() + timedelta(days=1)
        )

    def test_pemilik_bisa_hapus(self):
        self.client.force_login(self.pemilik)

        response = self.client.post(
            reverse("pinjam:hapus", args=[self.pinjam.pk])
        )

        self.assertRedirects(response, reverse("pinjam:daftar"))
        self.assertFalse(
            Pinjam.objects.filter(pk=self.pinjam.pk).exists()
        )

    def test_bukan_pemilik_tidak_bisa_hapus(self):
        self.client.force_login(self.peminjam)

        response = self.client.post(
            reverse("pinjam:hapus", args=[self.pinjam.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Pinjam.objects.filter(pk=self.pinjam.pk).exists()
        )

    def test_peminjam_bisa_ambil(self):
        self.client.force_login(self.peminjam)

        response = self.client.post(
            reverse("pinjam:ambil", args=[self.pinjam.pk])
        )

        self.pinjam.refresh_from_db()

        self.assertRedirects(
            response,
            reverse("pinjam:detail", args=[self.pinjam.pk])
        )
        self.assertEqual(self.pinjam.status, StatusPinjam.TAKEN)
        self.assertEqual(self.pinjam.taken_by, self.peminjam)

    def test_pemilik_bisa_selesai(self):
        self.pinjam.status = StatusPinjam.TAKEN
        self.pinjam.taken_by = self.peminjam
        self.pinjam.save()

        self.client.force_login(self.pemilik)

        response = self.client.post(
            reverse("pinjam:selesai", args=[self.pinjam.pk])
        )

        self.pinjam.refresh_from_db()

        self.assertEqual(self.pinjam.status, StatusPinjam.DONE)
        self.assertRedirects(
            response,
            reverse("pinjam:detail", args=[self.pinjam.pk])
        )

    def test_pemilik_tidak_bisa_ambil(self):
        self.client.force_login(self.pemilik)

        response = self.client.post(
            reverse("pinjam:ambil", args=[self.pinjam.pk])
        )

        self.pinjam.refresh_from_db()

        self.assertEqual(response.status_code, 409)
        self.assertEqual(self.pinjam.status, StatusPinjam.OPEN)
        self.assertIsNone(self.pinjam.taken_by)

    def test_bukan_pemilik_tidak_bisa_selesai(self):
        self.pinjam.status = StatusPinjam.TAKEN
        self.pinjam.taken_by = self.peminjam
        self.pinjam.save()

        self.client.force_login(self.peminjam)

        response = self.client.post(
            reverse("pinjam:selesai", args=[self.pinjam.pk])
        )

        self.pinjam.refresh_from_db()

        self.assertEqual(response.status_code, 404)
        self.assertEqual(self.pinjam.status, StatusPinjam.TAKEN)