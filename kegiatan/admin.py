from django.contrib import admin
from .models import Kegiatan, HariLibur, Kehadiran

admin.site.register(Kegiatan)
admin.site.register(HariLibur)
admin.site.register(Kehadiran)