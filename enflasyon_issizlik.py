import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

enf = pd.read_csv("enflasyon.csv") # if you receive error then plug in here
iszlk = pd.read_csv("issizlik.csv") # source of repository file in your computer

aylar = {"Ocak":1, "Şubat":2, "Mart":3, "Nisan":4, "Mayıs":5, "Haziran":6, "Temmuz":7, "Ağustos":8, "Eylül":9, "Ekim":10, "Kasım":11, "Aralık":12}

enf["Tarih"] = pd.to_datetime(enf["Yıl"].astype(str) + "-" + enf["Ay"].map(aylar).astype(str) + "-01")
iszlk["Tarih"] = pd.to_datetime(iszlk["Yıl"].astype(str) + "-" + iszlk["Ay"].map(aylar).astype(str) + "-01")

fig, ax1 = plt.subplots(figsize=(15, 7))
plt.title("Türkiye'de 2021 ve 2025 Arasında Enflasyon ve İşsizlik Yüzdelikleri Karşılaştırması")

ax1.plot(enf["Tarih"], enf["Yıllık Enflasyon"], marker="o", color="blue", label="Yıllık Enflasyon")
ax1.plot(enf["Tarih"], enf["Aylık Enflasyon"], marker="x", color="orange", label="Aylık Enflasyon")
ax1.set_xlabel("Tarih")
ax1.set_ylabel("Enflasyon Oranı")
ax1.yaxis.set_major_formatter(StrMethodFormatter('%{x:,.0f}'))

x_noktalari = enf["Tarih"][::2]
x_etiketleri = x_noktalari.dt.strftime("%B-%Y")

ax1.set_xticks(x_noktalari)
ax1.set_xticklabels(x_etiketleri, rotation=60)

ax2 = ax1.twinx()
ax2.plot(iszlk["Tarih"], iszlk["İşsizlik Oranı"], marker="s", color="green", label="İşsizlik Oranı")
ax2.set_ylabel("İşsizlik Oranı")
ax2.yaxis.set_major_formatter(StrMethodFormatter('%{x:,.0f}'))

ax1.legend(loc="upper left")
ax2.legend(loc="upper right")

plt.grid(True, linestyle="-", alpha=0.4)
plt.tight_layout()
plt.show()