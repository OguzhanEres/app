import sys
import os
import sys
import threading
import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkfont
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# 75 yemeklik tam veritabanı (Porsiyon bazlı değerler korunmuştur)
yemek_veritabani = [
    {"id": 1, "yemek_adi": "Haşlanmış Yumurta", "kalori_kcal": 78},
    {"id": 2, "yemek_adi": "Beyaz Peynir", "kalori_kcal": 85},
    {"id": 3, "yemek_adi": "Zeytin", "kalori_kcal": 45},
    {"id": 4, "yemek_adi": "Buğday Ekmeği", "kalori_kcal": 70},
    {"id": 5, "yemek_adi": "Simit", "kalori_kcal": 260},
    {"id": 6, "yemek_adi": "Mercimek Çorbası", "kalori_kcal": 180},
    {"id": 7, "yemek_adi": "Tavuk Göğsü Izgara", "kalori_kcal": 165},
    {"id": 8, "yemek_adi": "Izgara Köfte", "kalori_kcal": 280},
    {"id": 9, "yemek_adi": "Mantı", "kalori_kcal": 430},
    {"id": 10, "yemek_adi": "Lahmacun", "kalori_kcal": 350},
    {"id": 11, "yemek_adi": "Ayran", "kalori_kcal": 80},
    {"id": 12, "yemek_adi": "Protein Shake", "kalori_kcal": 160},
    {"id": 13, "yemek_adi": "Ezogelin Çorbası", "kalori_kcal": 145},
    {"id": 14, "yemek_adi": "Domates Çorbası", "kalori_kcal": 90},
    {"id": 15, "yemek_adi": "Yayla Çorbası", "kalori_kcal": 130},
    {"id": 16, "yemek_adi": "Tarhana Çorbası", "kalori_kcal": 155},
    {"id": 17, "yemek_adi": "Kelle Paça Çorbası", "kalori_kcal": 250},
    {"id": 18, "yemek_adi": "İşkembe Çorbası", "kalori_kcal": 190},
    {"id": 19, "yemek_adi": "Adana Kebap", "kalori_kcal": 620},
    {"id": 20, "yemek_adi": "Urfa Kebap", "kalori_kcal": 580},
    {"id": 21, "yemek_adi": "İskender Kebap", "kalori_kcal": 850},
    {"id": 22, "yemek_adi": "Kuzu Şiş", "kalori_kcal": 480},
    {"id": 23, "yemek_adi": "Tavuk Şiş", "kalori_kcal": 320},
    {"id": 24, "yemek_adi": "Etli Ekmek", "kalori_kcal": 550},
    {"id": 25, "yemek_adi": "Kıymalı Pide", "kalori_kcal": 590},
    {"id": 26, "yemek_adi": "Kaşarlı Pide", "kalori_kcal": 520},
    {"id": 27, "yemek_adi": "Kuşbaşılı Pide", "kalori_kcal": 610},
    {"id": 28, "yemek_adi": "Karışık Pizza", "kalori_kcal": 950},
    {"id": 29, "yemek_adi": "Hamburger", "kalori_kcal": 510},
    {"id": 30, "yemek_adi": "Cheeseburger", "kalori_kcal": 560},
    {"id": 31, "yemek_adi": "Patates Kızartması", "kalori_kcal": 320},
    {"id": 32, "yemek_adi": "Tavuk Nugget", "kalori_kcal": 280},
    {"id": 33, "yemek_adi": "Soğan Halkası", "kalori_kcal": 220},
    {"id": 34, "yemek_adi": "Zeytinyağlı Fasulye", "kalori_kcal": 120},
    {"id": 35, "yemek_adi": "Yaprak Sarma", "kalori_kcal": 180},
    {"id": 36, "yemek_adi": "Zeytinyağlı Barbunya", "kalori_kcal": 260},
    {"id": 37, "yemek_adi": "Enginar", "kalori_kcal": 150},
    {"id": 38, "yemek_adi": "Karnıyarık", "kalori_kcal": 240},
    {"id": 39, "yemek_adi": "İmam Bayıldı", "kalori_kcal": 210},
    {"id": 40, "yemek_adi": "Mücver", "kalori_kcal": 190},
    {"id": 41, "yemek_adi": "Pirinç Pilavı", "kalori_kcal": 310},
    {"id": 42, "yemek_adi": "Bulgur Pilavı", "kalori_kcal": 220},
    {"id": 43, "yemek_adi": "Spagetti Bolonez", "kalori_kcal": 450},
    {"id": 44, "yemek_adi": "Fettuccine Alfredo", "kalori_kcal": 650},
    {"id": 45, "yemek_adi": "Lazanya", "kalori_kcal": 580},
    {"id": 46, "yemek_adi": "Penne Arabiata", "kalori_kcal": 380},
    {"id": 47, "yemek_adi": "Makarna (Salçalı)", "kalori_kcal": 310},
    {"id": 48, "yemek_adi": "Erişte", "kalori_kcal": 340},
    {"id": 49, "yemek_adi": "Menemen", "kalori_kcal": 220},
    {"id": 50, "yemek_adi": "Sahanda Sucuk", "kalori_kcal": 350},
    {"id": 51, "yemek_adi": "Omlet (Peynirli)", "kalori_kcal": 210},
    {"id": 52, "yemek_adi": "Baklava", "kalori_kcal": 320},
    {"id": 53, "yemek_adi": "Sütlaç", "kalori_kcal": 285},
    {"id": 54, "yemek_adi": "Supangle", "kalori_kcal": 260},
    {"id": 55, "yemek_adi": "Kazandibi", "kalori_kcal": 210},
    {"id": 56, "yemek_adi": "Güllaç", "kalori_kcal": 240},
    {"id": 57, "yemek_adi": "Künefe", "kalori_kcal": 520},
    {"id": 58, "yemek_adi": "Revani", "kalori_kcal": 350},
    {"id": 59, "yemek_adi": "Şekerpare", "kalori_kcal": 280},
    {"id": 60, "yemek_adi": "İrmik Helvası", "kalori_kcal": 410},
    {"id": 61, "yemek_adi": "Muz", "kalori_kcal": 95},
    {"id": 62, "yemek_adi": "Elma", "kalori_kcal": 52},
    {"id": 63, "yemek_adi": "Portakal", "kalori_kcal": 47},
    {"id": 64, "yemek_adi": "Çilek (100g)", "kalori_kcal": 32},
    {"id": 65, "yemek_adi": "Kivi", "kalori_kcal": 60},
    {"id": 66, "yemek_adi": "Avokado", "kalori_kcal": 160},
    {"id": 67, "yemek_adi": "Ceviz", "kalori_kcal": 33},
    {"id": 68, "yemek_adi": "Badem", "kalori_kcal": 7},
    {"id": 69, "yemek_adi": "Fındık", "kalori_kcal": 6},
    {"id": 70, "yemek_adi": "Fıstık Ezmesi", "kalori_kcal": 95},
    {"id": 71, "yemek_adi": "Bal", "kalori_kcal": 64},
    {"id": 72, "yemek_adi": "Pekmez", "kalori_kcal": 60},
    {"id": 73, "yemek_adi": "Tahin", "kalori_kcal": 90},
    {"id": 74, "yemek_adi": "Reçel", "kalori_kcal": 55},
    {"id": 75, "yemek_adi": "Yulaf Ezmesi", "kalori_kcal": 150},
    {"id": 76, "yemek_adi": "Çoban Salata", "kalori_kcal": 110},
    {"id": 77, "yemek_adi": "Sezar Salata", "kalori_kcal": 440},
    {"id": 78, "yemek_adi": "Ton Balıklı Salata", "kalori_kcal": 290},
    {"id": 79, "yemek_adi": "Gavurdağı", "kalori_kcal": 185},
    {"id": 80, "yemek_adi": "Mevsim Salata", "kalori_kcal": 60},
    {"id": 81, "yemek_adi": "Kısır", "kalori_kcal": 210},
    {"id": 82, "yemek_adi": "Mercimek Köftesi", "kalori_kcal": 120},
    {"id": 83, "yemek_adi": "Humus", "kalori_kcal": 170},
    {"id": 84, "yemek_adi": "Haydari", "kalori_kcal": 125},
    {"id": 85, "yemek_adi": "Şakşuka", "kalori_kcal": 160},
    {"id": 86, "yemek_adi": "Kuru Fasulye", "kalori_kcal": 340},
    {"id": 87, "yemek_adi": "Nohut Yemeği", "kalori_kcal": 310},
    {"id": 88, "yemek_adi": "Bamya", "kalori_kcal": 85},
    {"id": 89, "yemek_adi": "Ispanak Yemeği", "kalori_kcal": 110},
    {"id": 90, "yemek_adi": "Pırasa", "kalori_kcal": 135},
    {"id": 91, "yemek_adi": "Et Sote", "kalori_kcal": 380},
    {"id": 92, "yemek_adi": "Tavuk Sote", "kalori_kcal": 290},
    {"id": 93, "yemek_adi": "Tas Kebabı", "kalori_kcal": 390},
    {"id": 94, "yemek_adi": "Orman Kebabı", "kalori_kcal": 320},
    {"id": 95, "yemek_adi": "İzmir Köfte", "kalori_kcal": 350},
    {"id": 96, "yemek_adi": "Kadınbudu Köfte", "kalori_kcal": 220},
    {"id": 97, "yemek_adi": "İçli Köfte", "kalori_kcal": 160},
    {"id": 98, "yemek_adi": "Arnavut Ciğeri", "kalori_kcal": 310},
    {"id": 99, "yemek_adi": "Hamsi Tava", "kalori_kcal": 350},
    {"id": 100, "yemek_adi": "Izgara Levrek", "kalori_kcal": 210},
    {"id": 101, "yemek_adi": "Izgara Çipura", "kalori_kcal": 240},
    {"id": 102, "yemek_adi": "Somon Izgara", "kalori_kcal": 360},
    {"id": 103, "yemek_adi": "Karides Güveç", "kalori_kcal": 230},
    {"id": 104, "yemek_adi": "Kalamar Tava", "kalori_kcal": 380},
    {"id": 105, "yemek_adi": "Açma", "kalori_kcal": 310},
    {"id": 106, "yemek_adi": "Poğaça", "kalori_kcal": 240},
    {"id": 107, "yemek_adi": "Sigara Böreği", "kalori_kcal": 80},
    {"id": 108, "yemek_adi": "Su Böreği", "kalori_kcal": 340},
    {"id": 109, "yemek_adi": "Paçanga Böreği", "kalori_kcal": 360},
    {"id": 110, "yemek_adi": "Gözleme", "kalori_kcal": 410},
    {"id": 111, "yemek_adi": "Boyoz", "kalori_kcal": 280},
    {"id": 112, "yemek_adi": "Kandil Simidi", "kalori_kcal": 85},
    {"id": 113, "yemek_adi": "Krep", "kalori_kcal": 110},
    {"id": 114, "yemek_adi": "Pankek", "kalori_kcal": 95},
    {"id": 115, "yemek_adi": "Waffle", "kalori_kcal": 550},
    {"id": 116, "yemek_adi": "Mozaik Pasta", "kalori_kcal": 310},
    {"id": 117, "yemek_adi": "Brownie", "kalori_kcal": 420},
    {"id": 118, "yemek_adi": "Tiramisu", "kalori_kcal": 380},
    {"id": 119, "yemek_adi": "Ekler", "kalori_kcal": 180},
    {"id": 120, "yemek_adi": "Profiterol", "kalori_kcal": 240},
    {"id": 121, "yemek_adi": "San Sebastian", "kalori_kcal": 450},
    {"id": 122, "yemek_adi": "Cheesecake", "kalori_kcal": 400},
    {"id": 123, "yemek_adi": "Magnolia", "kalori_kcal": 350},
    {"id": 124, "yemek_adi": "Trileçe", "kalori_kcal": 320},
    {"id": 125, "yemek_adi": "Tulumba", "kalori_kcal": 80},
    {"id": 126, "yemek_adi": "Lokma", "kalori_kcal": 120},
    {"id": 127, "yemek_adi": "Halka Tatlısı", "kalori_kcal": 250},
    {"id": 128, "yemek_adi": "Sütlü Nuriye", "kalori_kcal": 280},
    {"id": 129, "yemek_adi": "Bülbül Yuvası", "kalori_kcal": 310},
    {"id": 130, "yemek_adi": "Fıstıklı Sarma", "kalori_kcal": 350},
    {"id": 131, "yemek_adi": "Şöbiyet", "kalori_kcal": 340},
    {"id": 132, "yemek_adi": "Cezerye", "kalori_kcal": 140},
    {"id": 133, "yemek_adi": "Lokum", "kalori_kcal": 45},
    {"id": 134, "yemek_adi": "Kestane Şekeri", "kalori_kcal": 110},
    {"id": 135, "yemek_adi": "Pişmaniye", "kalori_kcal": 90},
    {"id": 136, "yemek_adi": "Kabak Tatlısı", "kalori_kcal": 180},
    {"id": 137, "yemek_adi": "Ayva Tatlısı", "kalori_kcal": 250},
    {"id": 138, "yemek_adi": "Aşure", "kalori_kcal": 350},
    {"id": 139, "yemek_adi": "Zerde", "kalori_kcal": 210},
    {"id": 140, "yemek_adi": "Keşkül", "kalori_kcal": 260},
    {"id": 141, "yemek_adi": "Kaymaklı Ekmek Kadayıfı", "kalori_kcal": 480},
    {"id": 142, "yemek_adi": "Tavuk Göğsü (Tatlı)", "kalori_kcal": 200},
    {"id": 143, "yemek_adi": "Puding", "kalori_kcal": 180},
    {"id": 144, "yemek_adi": "Dondurma (1 top)", "kalori_kcal": 75},
    {"id": 145, "yemek_adi": "Sorbe", "kalori_kcal": 60},
    {"id": 146, "yemek_adi": "Kola (330ml)", "kalori_kcal": 150},
    {"id": 147, "yemek_adi": "Limonata", "kalori_kcal": 110},
    {"id": 148, "yemek_adi": "Portakal Suyu", "kalori_kcal": 100},
    {"id": 149, "yemek_adi": "Soğuk Çay", "kalori_kcal": 90},
    {"id": 150, "yemek_adi": "Salgam Suyu", "kalori_kcal": 10},
    {"id": 151, "yemek_adi": "Kefir", "kalori_kcal": 110},
    {"id": 152, "yemek_adi": "Süt (200ml)", "kalori_kcal": 120},
    {"id": 153, "yemek_adi": "Sıcak Çikolata", "kalori_kcal": 220},
    {"id": 154, "yemek_adi": "Salep", "kalori_kcal": 180},
    {"id": 155, "yemek_adi": "Türk Kahvesi", "kalori_kcal": 2},
    {"id": 156, "yemek_adi": "Latte", "kalori_kcal": 120},
    {"id": 157, "yemek_adi": "Cappuccino", "kalori_kcal": 90},
    {"id": 158, "yemek_adi": "Americano", "kalori_kcal": 5},
    {"id": 159, "yemek_adi": "Mocha", "kalori_kcal": 250},
    {"id": 160, "yemek_adi": "Beyaz Çikolatalı Mocha", "kalori_kcal": 380},
    {"id": 161, "yemek_adi": "Filtre Kahve", "kalori_kcal": 2},
    {"id": 162, "yemek_adi": "Çay", "kalori_kcal": 1},
    {"id": 163, "yemek_adi": "Ihlamur", "kalori_kcal": 1},
    {"id": 164, "yemek_adi": "Yeşil Çay", "kalori_kcal": 1},
    {"id": 165, "yemek_adi": "Maden Suyu", "kalori_kcal": 0},
    {"id": 166, "yemek_adi": "Enerji İçeceği", "kalori_kcal": 140},
    {"id": 167, "yemek_adi": "Bira (50cl)", "kalori_kcal": 210},
    {"id": 168, "yemek_adi": "Şarap (1 kadeh)", "kalori_kcal": 120},
    {"id": 169, "yemek_adi": "Rakı (Tek)", "kalori_kcal": 115},
    {"id": 170, "yemek_adi": "Viski (Tek)", "kalori_kcal": 110},
    {"id": 171, "yemek_adi": "Votka (Tek)", "kalori_kcal": 110},
    {"id": 172, "yemek_adi": "Cin (Tek)", "kalori_kcal": 110},
    {"id": 173, "yemek_adi": "Konyak (Tek)", "kalori_kcal": 120},
    {"id": 174, "yemek_adi": "Liker (Tek)", "kalori_kcal": 150},
    {"id": 175, "yemek_adi": "Margarita", "kalori_kcal": 220},
    {"id": 176, "yemek_adi": "Mojito", "kalori_kcal": 160},
    {"id": 177, "yemek_adi": "Patlıcan Ezme", "kalori_kcal": 90},
    {"id": 178, "yemek_adi": "Muhammara", "kalori_kcal": 210},
    {"id": 179, "yemek_adi": "Cacık", "kalori_kcal": 85},
    {"id": 180, "yemek_adi": "Yoğurtlu Semizotu", "kalori_kcal": 120},
    {"id": 181, "yemek_adi": "Havuç Tarator", "kalori_kcal": 140},
    {"id": 182, "yemek_adi": "Borani", "kalori_kcal": 160},
    {"id": 183, "yemek_adi": "Közlenmiş Biber", "kalori_kcal": 45},
    {"id": 184, "yemek_adi": "Şakşuka", "kalori_kcal": 160},
    {"id": 185, "yemek_adi": "Zeytinyağlı Kereviz", "kalori_kcal": 120},
    {"id": 186, "yemek_adi": "Zeytinyağlı Pırasa", "kalori_kcal": 135},
    {"id": 187, "yemek_adi": "Barbunya Pilaki", "kalori_kcal": 280},
    {"id": 188, "yemek_adi": "İç Bakla", "kalori_kcal": 150},
    {"id": 189, "yemek_adi": "Deniz Börülcesi", "kalori_kcal": 80},
    {"id": 190, "yemek_adi": "Fava", "kalori_kcal": 165},
    {"id": 191, "yemek_adi": "Lakerda", "kalori_kcal": 220},
    {"id": 192, "yemek_adi": "Çiroz", "kalori_kcal": 180},
    {"id": 193, "yemek_adi": "Tarama", "kalori_kcal": 350},
    {"id": 194, "yemek_adi": "Ahtapot Salatası", "kalori_kcal": 190},
    {"id": 195, "yemek_adi": "Karides Söğüş", "kalori_kcal": 120},
    {"id": 196, "yemek_adi": "Midye Dolma", "kalori_kcal": 35},
    {"id": 197, "yemek_adi": "Midye Tava", "kalori_kcal": 280},
    {"id": 198, "yemek_adi": "Kokoreç (Çeyrek)", "kalori_kcal": 350},
    {"id": 199, "yemek_adi": "Uykuluk", "kalori_kcal": 420},
    {"id": 200, "yemek_adi": "Dalak", "kalori_kcal": 140},
    {"id": 201, "yemek_adi": "Yürek", "kalori_kcal": 160},
    {"id": 202, "yemek_adi": "Böbrek", "kalori_kcal": 130},
    {"id": 203, "yemek_adi": "Paça Çorbası", "kalori_kcal": 250},
    {"id": 204, "yemek_adi": "Beyin Salatası", "kalori_kcal": 180},
    {"id": 205, "yemek_adi": "Dil Söğüş", "kalori_kcal": 190},
    {"id": 206, "yemek_adi": "Pastırma", "kalori_kcal": 80},
    {"id": 207, "yemek_adi": "Sucuk", "kalori_kcal": 120},
    {"id": 208, "yemek_adi": "Salam", "kalori_kcal": 90},
    {"id": 209, "yemek_adi": "Sosis", "kalori_kcal": 110},
    {"id": 210, "yemek_adi": "Jambon", "kalori_kcal": 60},
    {"id": 211, "yemek_adi": "Kavurma", "kalori_kcal": 340},
    {"id": 212, "yemek_adi": "Etli Kuru Fasulye", "kalori_kcal": 380},
    {"id": 213, "yemek_adi": "Etli Nohut", "kalori_kcal": 360},
    {"id": 214, "yemek_adi": "Etli Bamya", "kalori_kcal": 180},
    {"id": 215, "yemek_adi": "Etli Bezelye", "kalori_kcal": 220},
    {"id": 216, "yemek_adi": "Etli Türlü", "kalori_kcal": 240},
    {"id": 217, "yemek_adi": "Güveç (Kuzu)", "kalori_kcal": 450},
    {"id": 218, "yemek_adi": "Hünkar Beğendi", "kalori_kcal": 480},
    {"id": 219, "yemek_adi": "Ali Nazik", "kalori_kcal": 420},
    {"id": 220, "yemek_adi": "Abugannuş", "kalori_kcal": 180},
    {"id": 221, "yemek_adi": "Kuzu Tandır", "kalori_kcal": 550},
    {"id": 222, "yemek_adi": "Kuzu İncik", "kalori_kcal": 480},
    {"id": 223, "yemek_adi": "Kuzu Pirzola", "kalori_kcal": 350},
    {"id": 224, "yemek_adi": "Dana Biftek", "kalori_kcal": 320},
    {"id": 225, "yemek_adi": "Dana Antrikot", "kalori_kcal": 420},
    {"id": 226, "yemek_adi": "Dana Bonfile", "kalori_kcal": 280},
    {"id": 227, "yemek_adi": "Dana Nuar", "kalori_kcal": 240},
    {"id": 228, "yemek_adi": "Rosto", "kalori_kcal": 340},
    {"id": 229, "yemek_adi": "Dalyan Köfte", "kalori_kcal": 380},
    {"id": 230, "yemek_adi": "İnegöl Köfte", "kalori_kcal": 280},
    {"id": 231, "yemek_adi": "Tekirdağ Köfte", "kalori_kcal": 290},
    {"id": 232, "yemek_adi": "Akçaabat Köfte", "kalori_kcal": 310},
    {"id": 233, "yemek_adi": "Islama Köfte", "kalori_kcal": 450},
    {"id": 234, "yemek_adi": "Tire Şiş Köfte", "kalori_kcal": 380},
    {"id": 235, "yemek_adi": "Sulu Köfte", "kalori_kcal": 240},
    {"id": 236, "yemek_adi": "Ekşili Köfte", "kalori_kcal": 260},
    {"id": 237, "yemek_adi": "Fellah Köftesi", "kalori_kcal": 280},
    {"id": 238, "yemek_adi": "Analı Kızlı", "kalori_kcal": 340},
    {"id": 239, "yemek_adi": "Yuvalama", "kalori_kcal": 380},
    {"id": 240, "yemek_adi": "Beyran", "kalori_kcal": 420},
    {"id": 241, "yemek_adi": "Tepsi Kebabı", "kalori_kcal": 520},
    {"id": 242, "yemek_adi": "Kağıt Kebabı", "kalori_kcal": 480},
    {"id": 243, "yemek_adi": "Manisa Kebabı", "kalori_kcal": 550},
    {"id": 244, "yemek_adi": "Bursa Kebabı", "kalori_kcal": 850},
    {"id": 245, "yemek_adi": "Pideli Köfte", "kalori_kcal": 680},
    {"id": 246, "yemek_adi": "Beyti Sarma", "kalori_kcal": 780},
    {"id": 247, "yemek_adi": "Vali Kebabı", "kalori_kcal": 1200},
    {"id": 248, "yemek_adi": "Patlıcan Kebabı", "kalori_kcal": 580},
    {"id": 249, "yemek_adi": "Domates Kebabı", "kalori_kcal": 480},
    {"id": 250, "yemek_adi": "Soğan Kebabı", "kalori_kcal": 520},
    {"id": 251, "yemek_adi": "Keme Kebabı", "kalori_kcal": 550},
    {"id": 252, "yemek_adi": "Yenidünya Kebabı", "kalori_kcal": 420},
    {"id": 253, "yemek_adi": "Simit Kebabı", "kalori_kcal": 620},
    {"id": 254, "yemek_adi": "Oruk Kebabı", "kalori_kcal": 580},
    {"id": 255, "yemek_adi": "Altı Ezmeli Kebap", "kalori_kcal": 650},
    {"id": 256, "yemek_adi": "Yoğurtlu Kebap", "kalori_kcal": 720},
    {"id": 257, "yemek_adi": "Söğürme Kebap", "kalori_kcal": 480},
    {"id": 258, "yemek_adi": "Çöp Şiş", "kalori_kcal": 450},
    {"id": 259, "yemek_adi": "Bıldırcın Izgara", "kalori_kcal": 280},
    {"id": 260, "yemek_adi": "Ördek Portakallı", "kalori_kcal": 650},
    {"id": 261, "yemek_adi": "Kaz Eti Pilavlı", "kalori_kcal": 850},
    {"id": 262, "yemek_adi": "Tavuk Kanat", "kalori_kcal": 450},
    {"id": 263, "yemek_adi": "Tavuk But", "kalori_kcal": 380},
    {"id": 264, "yemek_adi": "Tavuk Şinitzel", "kalori_kcal": 420},
    {"id": 265, "yemek_adi": "Tavuk Cordon Bleu", "kalori_kcal": 550},
    {"id": 266, "yemek_adi": "Tavuk Fajita", "kalori_kcal": 480},
    {"id": 267, "yemek_adi": "Et Fajita", "kalori_kcal": 520},
    {"id": 268, "yemek_adi": "Taco", "kalori_kcal": 220},
    {"id": 269, "yemek_adi": "Burrito", "kalori_kcal": 650},
    {"id": 270, "yemek_adi": "Quesadilla", "kalori_kcal": 580},
    {"id": 271, "yemek_adi": "Nachos", "kalori_kcal": 450},
    {"id": 272, "yemek_adi": "Guacamole", "kalori_kcal": 160},
    {"id": 273, "yemek_adi": "Salsa Sos", "kalori_kcal": 30},
    {"id": 274, "yemek_adi": "Falafel", "kalori_kcal": 350},
    {"id": 275, "yemek_adi": "Tabule", "kalori_kcal": 180},
    {"id": 276, "yemek_adi": "Fattuş", "kalori_kcal": 210},
    {"id": 277, "yemek_adi": "Mütebbel", "kalori_kcal": 160},
    {"id": 278, "yemek_adi": "Şavurma", "kalori_kcal": 550},
    {"id": 279, "yemek_adi": "Küşleme", "kalori_kcal": 380},
    {"id": 280, "yemek_adi": "Şaşlık", "kalori_kcal": 480},
    {"id": 281, "yemek_adi": "Kuzu Gerdan", "kalori_kcal": 520},
    {"id": 282, "yemek_adi": "Kuzu Kelle", "kalori_kcal": 650},
    {"id": 283, "yemek_adi": "Beyin Haşlama", "kalori_kcal": 180},
    {"id": 284, "yemek_adi": "Koç Yumurtası", "kalori_kcal": 250},
    {"id": 285, "yemek_adi": "İşkembe Tava", "kalori_kcal": 380},
    {"id": 286, "yemek_adi": "Ciğer Tava", "kalori_kcal": 350},
    {"id": 287, "yemek_adi": "Edirne Ciğeri", "kalori_kcal": 420},
    {"id": 288, "yemek_adi": "Çiğ Köfte", "kalori_kcal": 180},
    {"id": 289, "yemek_adi": "İçli Köfte Haşlama", "kalori_kcal": 160},
    {"id": 290, "yemek_adi": "İçli Köfte Kızartma", "kalori_kcal": 250},
    {"id": 291, "yemek_adi": "Sıkma", "kalori_kcal": 320},
    {"id": 292, "yemek_adi": "Bözleme", "kalori_kcal": 450},
    {"id": 293, "yemek_adi": "Kömbe", "kalori_kcal": 520},
    {"id": 294, "yemek_adi": "Katmer (Tuzlu)", "kalori_kcal": 480},
    {"id": 295, "yemek_adi": "Katmer (Tatlı)", "kalori_kcal": 850},
    {"id": 296, "yemek_adi": "Susamlı Çubuk", "kalori_kcal": 45},
    {"id": 297, "yemek_adi": "Galeta", "kalori_kcal": 35},
    {"id": 298, "yemek_adi": "Grissini", "kalori_kcal": 30},
    {"id": 299, "yemek_adi": "Kruton", "kalori_kcal": 50},
    {"id": 300, "yemek_adi": "Mısır Ekmeği", "kalori_kcal": 180},
    {"id": 301, "yemek_adi": "Çavdar Ekmeği", "kalori_kcal": 65},
    {"id": 302, "yemek_adi": "Yulaf Ekmeği", "kalori_kcal": 75},
    {"id": 303, "yemek_adi": "Kepek Ekmeği", "kalori_kcal": 60},
    {"id": 304, "yemek_adi": "Tam Tahıllı Ekmek", "kalori_kcal": 70},
    {"id": 305, "yemek_adi": "Lavaş", "kalori_kcal": 180},
    {"id": 306, "yemek_adi": "Yufka", "kalori_kcal": 150},
    {"id": 307, "yemek_adi": "Bazlama", "kalori_kcal": 280},
    {"id": 308, "yemek_adi": "Pide (Ramazan)", "kalori_kcal": 250},
    {"id": 309, "yemek_adi": "Tırnak Pidesi", "kalori_kcal": 210},
    {"id": 310, "yemek_adi": "Baget Ekmek", "kalori_kcal": 280},
    {"id": 311, "yemek_adi": "Ciabatta", "kalori_kcal": 240},
    {"id": 312, "yemek_adi": "Focaccia", "kalori_kcal": 320},
    {"id": 313, "yemek_adi": "Brioche", "kalori_kcal": 380},
    {"id": 314, "yemek_adi": "Kruvasan", "kalori_kcal": 420},
    {"id": 315, "yemek_adi": "Donut", "kalori_kcal": 350},
    {"id": 316, "yemek_adi": "Muffin", "kalori_kcal": 320},
    {"id": 317, "yemek_adi": "Kek (Sade)", "kalori_kcal": 280},
    {"id": 318, "yemek_adi": "Kek (Kakaolu)", "kalori_kcal": 310},
    {"id": 319, "yemek_adi": "Islak Kek", "kalori_kcal": 380},
    {"id": 320, "yemek_adi": "Havuçlu Kek", "kalori_kcal": 350},
    {"id": 321, "yemek_adi": "Limonlu Kek", "kalori_kcal": 320},
    {"id": 322, "yemek_adi": "Üzümlü Kek", "kalori_kcal": 330},
    {"id": 323, "yemek_adi": "Elmalı Turta", "kalori_kcal": 420},
    {"id": 324, "yemek_adi": "Vişneli Turta", "kalori_kcal": 410},
    {"id": 325, "yemek_adi": "Çikolatalı Pasta", "kalori_kcal": 480},
    {"id": 326, "yemek_adi": "Meyveli Pasta", "kalori_kcal": 380},
    {"id": 327, "yemek_adi": "Karaköy Poğaçası", "kalori_kcal": 350},
    {"id": 328, "yemek_adi": "Dereotlu Poğaça", "kalori_kcal": 280},
    {"id": 329, "yemek_adi": "Sade Poğaça", "kalori_kcal": 240},
    {"id": 330, "yemek_adi": "Peynirli Poğaça", "kalori_kcal": 280},
    {"id": 331, "yemek_adi": "Zeytinli Poğaça", "kalori_kcal": 310},
    {"id": 332, "yemek_adi": "Kıymalı Poğaça", "kalori_kcal": 340},
    {"id": 333, "yemek_adi": "Sakallı Poğaça", "kalori_kcal": 180},
    {"id": 334, "yemek_adi": "Peynirli Börek", "kalori_kcal": 320},
    {"id": 335, "yemek_adi": "Kıymalı Börek", "kalori_kcal": 360},
    {"id": 336, "yemek_adi": "Ispanaklı Börek", "kalori_kcal": 280},
    {"id": 337, "yemek_adi": "Patatesli Börek", "kalori_kcal": 340},
    {"id": 338, "yemek_adi": "Laz Böreği", "kalori_kcal": 450},
    {"id": 339, "yemek_adi": "Kürt Böreği", "kalori_kcal": 380},
    {"id": 340, "yemek_adi": "Sarıyer Böreği", "kalori_kcal": 420},
    {"id": 341, "yemek_adi": "Talaş Böreği", "kalori_kcal": 480},
    {"id": 342, "yemek_adi": "Muska Böreği", "kalori_kcal": 120},
    {"id": 343, "yemek_adi": "Avcı Böreği", "kalori_kcal": 280},
    {"id": 344, "yemek_adi": "Çi Börek", "kalori_kcal": 350},
    {"id": 345, "yemek_adi": "Puf Böreği", "kalori_kcal": 320},
    {"id": 346, "yemek_adi": "Milföy Böreği", "kalori_kcal": 380},
    {"id": 347, "yemek_adi": "Kayıp Börek", "kalori_kcal": 240},
    {"id": 348, "yemek_adi": "Arnavut Böreği", "kalori_kcal": 420},
    {"id": 349, "yemek_adi": "Boşnak Böreği", "kalori_kcal": 450},
    {"id": 350, "yemek_adi": "Sigara Böreği (Kızartma)", "kalori_kcal": 80},
    {"id": 351, "yemek_adi": "Sigara Böreği (Fırın)", "kalori_kcal": 55},
    {"id": 352, "yemek_adi": "Kumpir (Sade)", "kalori_kcal": 350},
    {"id": 353, "yemek_adi": "Kumpir (Karışık)", "kalori_kcal": 850},
    {"id": 354, "yemek_adi": "Patso", "kalori_kcal": 650},
    {"id": 355, "yemek_adi": "Kumru", "kalori_kcal": 750},
    {"id": 356, "yemek_adi": "Ayvalık Tostu", "kalori_kcal": 680},
    {"id": 357, "yemek_adi": "Yengen Tost", "kalori_kcal": 720},
    {"id": 358, "yemek_adi": "Karışık Tost", "kalori_kcal": 450},
    {"id": 359, "yemek_adi": "Kaşarlı Tost", "kalori_kcal": 380},
    {"id": 360, "yemek_adi": "Beyaz Peynirli Tost", "kalori_kcal": 320},
    {"id": 361, "yemek_adi": "Sucuklu Tost", "kalori_kcal": 480},
    {"id": 362, "yemek_adi": "Bazlama Tost", "kalori_kcal": 550},
    {"id": 363, "yemek_adi": "Kavurmalı Tost", "kalori_kcal": 620},
    {"id": 364, "yemek_adi": "Sandviç (Ton Balıklı)", "kalori_kcal": 420},
    {"id": 365, "yemek_adi": "Sandviç (Tavuklu)", "kalori_kcal": 380},
    {"id": 366, "yemek_adi": "Sandviç (Sebzeli)", "kalori_kcal": 280},
    {"id": 367, "yemek_adi": "Sandviç (Peynirli)", "kalori_kcal": 310},
    {"id": 368, "yemek_adi": "Sandviç (Salamlı)", "kalori_kcal": 340},
    {"id": 369, "yemek_adi": "Sandviç (Jambonlu)", "kalori_kcal": 320},
    {"id": 370, "yemek_adi": "Kavurmalı Yumurta", "kalori_kcal": 450},
    {"id": 371, "yemek_adi": "Pastırmalı Yumurta", "kalori_kcal": 420},
    {"id": 372, "yemek_adi": "Sucuklu Yumurta", "kalori_kcal": 480},
    {"id": 373, "yemek_adi": "Ispanaklı Yumurta", "kalori_kcal": 220},
    {"id": 374, "yemek_adi": "Patatesli Yumurta", "kalori_kcal": 350},
    {"id": 375, "yemek_adi": "Peynirli Yumurta", "kalori_kcal": 280},
    {"id": 376, "yemek_adi": "Kıymalı Yumurta", "kalori_kcal": 410},
    {"id": 377, "yemek_adi": "Mantar Yumurta", "kalori_kcal": 240},
    {"id": 378, "yemek_adi": "Soğanlı Yumurta", "kalori_kcal": 190},
    {"id": 379, "yemek_adi": "Çılbır", "kalori_kcal": 280},
    {"id": 380, "yemek_adi": "Poşe Yumurta", "kalori_kcal": 78},
    {"id": 381, "yemek_adi": "Benedict Yumurta", "kalori_kcal": 450},
    {"id": 382, "yemek_adi": "Sahanda Yumurta", "kalori_kcal": 140},
    {"id": 383, "yemek_adi": "Yumurta Salatası", "kalori_kcal": 220},
    {"id": 384, "yemek_adi": "Mıhlama", "kalori_kcal": 650},
    {"id": 385, "yemek_adi": "Kuymak", "kalori_kcal": 650},
    {"id": 386, "yemek_adi": "Pağa", "kalori_kcal": 320},
    {"id": 387, "yemek_adi": "Sıkma (Peynirli)", "kalori_kcal": 350},
    {"id": 388, "yemek_adi": "Sıkma (Patatesli)", "kalori_kcal": 380},
    {"id": 389, "yemek_adi": "Sıkma (Ispanaklı)", "kalori_kcal": 320},
    {"id": 390, "yemek_adi": "Pirinç Pilavı (Nohutlu)", "kalori_kcal": 350},
    {"id": 391, "yemek_adi": "Pirinç Pilavı (Şehriyeli)", "kalori_kcal": 320},
    {"id": 392, "yemek_adi": "Pirinç Pilavı (Etli)", "kalori_kcal": 480},
    {"id": 393, "yemek_adi": "Pirinç Pilavı (Tavuklu)", "kalori_kcal": 420},
    {"id": 394, "yemek_adi": "Pirinç Pilavı (Sebzeli)", "kalori_kcal": 280},
    {"id": 395, "yemek_adi": "Bulgur Pilavı (Mercimekli)", "kalori_kcal": 240},
    {"id": 396, "yemek_adi": "Bulgur Pilavı (Domatesli)", "kalori_kcal": 220},
    {"id": 397, "yemek_adi": "Bulgur Pilavı (Etli)", "kalori_kcal": 410},
    {"id": 398, "yemek_adi": "Bulgur Pilavı (Tavuklu)", "kalori_kcal": 380},
    {"id": 399, "yemek_adi": "İç Pilav", "kalori_kcal": 450},
    {"id": 400, "yemek_adi": "Perde Pilavı", "kalori_kcal": 650},
    {"id": 401, "yemek_adi": "Özbek Pilavı", "kalori_kcal": 580},
    {"id": 402, "yemek_adi": "Buhara Pilavı", "kalori_kcal": 550},
    {"id": 403, "yemek_adi": "Acem Pilavı", "kalori_kcal": 520},
    {"id": 404, "yemek_adi": "Hamsili Pilav", "kalori_kcal": 480},
    {"id": 405, "yemek_adi": "Meyhane Pilavı", "kalori_kcal": 320},
    {"id": 406, "yemek_adi": "Kuskus Pilavı", "kalori_kcal": 310},
    {"id": 407, "yemek_adi": "Makarna (Peynirli)", "kalori_kcal": 380},
    {"id": 408, "yemek_adi": "Makarna (Kıymalı)", "kalori_kcal": 450},
    {"id": 409, "yemek_adi": "Makarna (Domatesli)", "kalori_kcal": 310},
    {"id": 410, "yemek_adi": "Makarna (Sebzeli)", "kalori_kcal": 280},
    {"id": 411, "yemek_adi": "Makarna (Ton Balıklı)", "kalori_kcal": 410},
    {"id": 412, "yemek_adi": "Makarna (Pesto Soslu)", "kalori_kcal": 480},
    {"id": 413, "yemek_adi": "Makarna (Mantarlı)", "kalori_kcal": 350},
    {"id": 414, "yemek_adi": "Makarna (Kremalı Tavuklu)", "kalori_kcal": 620},
    {"id": 415, "yemek_adi": "Kuskus Salatası", "kalori_kcal": 210},
    {"id": 416, "yemek_adi": "Şehriye Salatası", "kalori_kcal": 190},
    {"id": 417, "yemek_adi": "Pirinç Salatası", "kalori_kcal": 240},
    {"id": 418, "yemek_adi": "Mercimek Salatası", "kalori_kcal": 180},
    {"id": 419, "yemek_adi": "Nohut Salatası", "kalori_kcal": 220},
    {"id": 420, "yemek_adi": "Fasulye Salatası", "kalori_kcal": 160},
    {"id": 421, "yemek_adi": "Pancar Salatası", "kalori_kcal": 110},
    {"id": 422, "yemek_adi": "Havuç Salatası", "kalori_kcal": 95},
    {"id": 423, "yemek_adi": "Lahana Salatası", "kalori_kcal": 120},
    {"id": 424, "yemek_adi": "Brokoli Salatası", "kalori_kcal": 130},
    {"id": 425, "yemek_adi": "Karnabahar Salatası", "kalori_kcal": 120},
    {"id": 426, "yemek_adi": "Kereviz Salatası", "kalori_kcal": 150},
    {"id": 427, "yemek_adi": "Portakal (Meyve)", "kalori_kcal": 47},
    {"id": 428, "yemek_adi": "Mandalina", "kalori_kcal": 40},
    {"id": 429, "yemek_adi": "Greyfurt", "kalori_kcal": 42},
    {"id": 430, "yemek_adi": "Limon", "kalori_kcal": 29},
    {"id": 431, "yemek_adi": "Üzüm", "kalori_kcal": 67},
    {"id": 432, "yemek_adi": "İncir", "kalori_kcal": 74},
    {"id": 433, "yemek_adi": "Kavun", "kalori_kcal": 34},
    {"id": 434, "yemek_adi": "Karpuz", "kalori_kcal": 30},
    {"id": 435, "yemek_adi": "Şeftali", "kalori_kcal": 39},
    {"id": 436, "yemek_adi": "Kayısı", "kalori_kcal": 48},
    {"id": 437, "yemek_adi": "Erik", "kalori_kcal": 46},
    {"id": 438, "yemek_adi": "Kiraz", "kalori_kcal": 50},
    {"id": 439, "yemek_adi": "Vişne", "kalori_kcal": 50},
    {"id": 440, "yemek_adi": "Armut", "kalori_kcal": 57},
    {"id": 441, "yemek_adi": "Ayva", "kalori_kcal": 57},
    {"id": 442, "yemek_adi": "Nar", "kalori_kcal": 83},
    {"id": 443, "yemek_adi": "Hurma", "kalori_kcal": 277},
    {"id": 444, "yemek_adi": "Dut", "kalori_kcal": 43},
    {"id": 445, "yemek_adi": "Ananas", "kalori_kcal": 50},
    {"id": 446, "yemek_adi": "Mango", "kalori_kcal": 60},
    {"id": 447, "yemek_adi": "Papaya", "kalori_kcal": 43},
    {"id": 448, "yemek_adi": "Hindistan Cevizi", "kalori_kcal": 354},
    {"id": 449, "yemek_adi": "Böğürtlen", "kalori_kcal": 43},
    {"id": 450, "yemek_adi": "Ahududu", "kalori_kcal": 52},
    {"id": 451, "yemek_adi": "Yaban Mersini", "kalori_kcal": 57},
    {"id": 452, "yemek_adi": "Kızılcık", "kalori_kcal": 46},
    {"id": 453, "yemek_adi": "Kuşburnu", "kalori_kcal": 162},
    {"id": 454, "yemek_adi": "Muşmula", "kalori_kcal": 47},
    {"id": 455, "yemek_adi": "Hünnap", "kalori_kcal": 79},
    {"id": 456, "yemek_adi": "Kestane (Haşlanmış)", "kalori_kcal": 130},
    {"id": 457, "yemek_adi": "Kestane (Közlenmiş)", "kalori_kcal": 200},
    {"id": 458, "yemek_adi": "Antep Fıstığı", "kalori_kcal": 562},
    {"id": 459, "yemek_adi": "Yer Fıstığı", "kalori_kcal": 567},
    {"id": 460, "yemek_adi": "Kaju", "kalori_kcal": 553},
    {"id": 461, "yemek_adi": "Brezilya Cevizi", "kalori_kcal": 656},
    {"id": 462, "yemek_adi": "Pekan Cevizi", "kalori_kcal": 691},
    {"id": 463, "yemek_adi": "Makadamya", "kalori_kcal": 718},
    {"id": 464, "yemek_adi": "Kabak Çekirdeği", "kalori_kcal": 559},
    {"id": 465, "yemek_adi": "Ay Çekirdeği", "kalori_kcal": 584},
    {"id": 466, "yemek_adi": "Leblebi", "kalori_kcal": 364},
    {"id": 467, "yemek_adi": "Mısır Patlağı", "kalori_kcal": 387},
    {"id": 468, "yemek_adi": "Patates Cipsi", "kalori_kcal": 536},
    {"id": 469, "yemek_adi": "Mısır Cipsi", "kalori_kcal": 497},
    {"id": 470, "yemek_adi": "Kraker", "kalori_kcal": 420},
    {"id": 471, "yemek_adi": "Bisküvi (Sade)", "kalori_kcal": 440},
    {"id": 472, "yemek_adi": "Bisküvi (Kremalı)", "kalori_kcal": 500},
    {"id": 473, "yemek_adi": "Gofret", "kalori_kcal": 520},
    {"id": 474, "yemek_adi": "Çikolata (Sütlü)", "kalori_kcal": 535},
    {"id": 475, "yemek_adi": "Çikolata (Bitter)", "kalori_kcal": 546},
    {"id": 476, "yemek_adi": "Çikolata (Beyaz)", "kalori_kcal": 539},
    {"id": 477, "yemek_adi": "Jelibon", "kalori_kcal": 343},
    {"id": 478, "yemek_adi": "Lolipop", "kalori_kcal": 390},
    {"id": 479, "yemek_adi": "Sakız", "kalori_kcal": 2},
    {"id": 480, "yemek_adi": "Marshmallow", "kalori_kcal": 318},
    {"id": 481, "yemek_adi": "Karamel", "kalori_kcal": 382},
    {"id": 482, "yemek_adi": "Meyve Barı", "kalori_kcal": 350},
    {"id": 483, "yemek_adi": "Protein Bar", "kalori_kcal": 400},
    {"id": 484, "yemek_adi": "Granola", "kalori_kcal": 471},
    {"id": 485, "yemek_adi": "Mısır Gevreği", "kalori_kcal": 375},
    {"id": 486, "yemek_adi": "Yulaf Lapası", "kalori_kcal": 150},
    {"id": 487, "yemek_adi": "Chia Puding", "kalori_kcal": 220},
    {"id": 488, "yemek_adi": "Keten Tohumu", "kalori_kcal": 534},
    {"id": 489, "yemek_adi": "Susam", "kalori_kcal": 573},
    {"id": 490, "yemek_adi": "Çörek Otu", "kalori_kcal": 345},
    {"id": 491, "yemek_adi": "Haşhaş", "kalori_kcal": 525},
    {"id": 492, "yemek_adi": "Kendir Tohumu", "kalori_kcal": 553},
    {"id": 493, "yemek_adi": "Mayonez", "kalori_kcal": 680},
    {"id": 494, "yemek_adi": "Ketçap", "kalori_kcal": 110},
    {"id": 495, "yemek_adi": "Hardal", "kalori_kcal": 66},
    {"id": 496, "yemek_adi": "Barbekü Sos", "kalori_kcal": 172},
    {"id": 497, "yemek_adi": "Soya Sosu", "kalori_kcal": 53},
    {"id": 498, "yemek_adi": "Nar Ekşisi", "kalori_kcal": 300},
    {"id": 499, "yemek_adi": "Sirke", "kalori_kcal": 18},
    {"id": 500, "yemek_adi": "Limon Suyu", "kalori_kcal": 22},
    {"id": 501, "yemek_adi": "Tavuk Suyu", "kalori_kcal": 36},
    {"id": 502, "yemek_adi": "Et Suyu", "kalori_kcal": 45},
    {"id": 503, "yemek_adi": "Sebze Suyu", "kalori_kcal": 15},
    {"id": 504, "yemek_adi": "İlikli Kemik Suyu", "kalori_kcal": 60},
    {"id": 505, "yemek_adi": "Krema", "kalori_kcal": 345},
    {"id": 506, "yemek_adi": "Süt Tozu", "kalori_kcal": 496},
    {"id": 507, "yemek_adi": "Kondanse Süt", "kalori_kcal": 321},
    {"id": 508, "yemek_adi": "Soya Sütü", "kalori_kcal": 54},
    {"id": 509, "yemek_adi": "Badem Sütü", "kalori_kcal": 15},
    {"id": 510, "yemek_adi": "Yulaf Sütü", "kalori_kcal": 45},
    {"id": 511, "yemek_adi": "Hindistan Cevizi Sütü", "kalori_kcal": 230},
    {"id": 512, "yemek_adi": "Pirinç Sütü", "kalori_kcal": 47},
    {"id": 513, "yemek_adi": "Tofu", "kalori_kcal": 76},
    {"id": 514, "yemek_adi": "Tempeh", "kalori_kcal": 192},
    {"id": 515, "yemek_adi": "Seitan", "kalori_kcal": 370},
    {"id": 516, "yemek_adi": "Vişne Suyu", "kalori_kcal": 50},
    {"id": 517, "yemek_adi": "Üzüm Suyu", "kalori_kcal": 70},
    {"id": 518, "yemek_adi": "Elma Suyu", "kalori_kcal": 46},
    {"id": 519, "yemek_adi": "Kayısı Suyu", "kalori_kcal": 48},
    {"id": 520, "yemek_adi": "Şeftali Suyu", "kalori_kcal": 45},
    {"id": 521, "yemek_adi": "Karışık Meyve Suyu", "kalori_kcal": 55},
    {"id": 522, "yemek_adi": "Domates Suyu", "kalori_kcal": 17},
    {"id": 523, "yemek_adi": "Havuç Suyu", "kalori_kcal": 40},
    {"id": 524, "yemek_adi": "Nar Suyu", "kalori_kcal": 60},
    {"id": 525, "yemek_adi": "Ananas Suyu", "kalori_kcal": 50},
    {"id": 526, "yemek_adi": "Muzlu Süt", "kalori_kcal": 85},
    {"id": 527, "yemek_adi": "Çilekli Süt", "kalori_kcal": 80},
    {"id": 528, "yemek_adi": "Kakaolu Süt", "kalori_kcal": 90},
    {"id": 529, "yemek_adi": "Milkshake", "kalori_kcal": 350},
    {"id": 530, "yemek_adi": "Smoothie", "kalori_kcal": 250},
    {"id": 531, "yemek_adi": "Gazoz", "kalori_kcal": 130},
    {"id": 532, "yemek_adi": "Meyveli Soda", "kalori_kcal": 80},
    {"id": 533, "yemek_adi": "Tonic", "kalori_kcal": 120},
    {"id": 534, "yemek_adi": "Zencefilli Gazoz", "kalori_kcal": 130},
    {"id": 535, "yemek_adi": "Boza", "kalori_kcal": 250},
    {"id": 536, "yemek_adi": "Şıra", "kalori_kcal": 150},
    {"id": 537, "yemek_adi": "Kımız", "kalori_kcal": 45},
    {"id": 538, "yemek_adi": "Kvass", "kalori_kcal": 30},
    {"id": 539, "yemek_adi": "Sake", "kalori_kcal": 134},
    {"id": 540, "yemek_adi": "Soju", "kalori_kcal": 540},
    {"id": 541, "yemek_adi": "Uzo", "kalori_kcal": 230},
    {"id": 542, "yemek_adi": "Grappa", "kalori_kcal": 240},
    {"id": 543, "yemek_adi": "Vermut", "kalori_kcal": 160},
    {"id": 544, "yemek_adi": "Konyak", "kalori_kcal": 240},
    {"id": 545, "yemek_adi": "Şampanya", "kalori_kcal": 95},
    {"id": 546, "yemek_adi": "Cider", "kalori_kcal": 210},
    {"id": 547, "yemek_adi": "Sangria", "kalori_kcal": 170},
    {"id": 548, "yemek_adi": "Bloody Mary", "kalori_kcal": 120},
    {"id": 549, "yemek_adi": "Piña Colada", "kalori_kcal": 450},
    {"id": 550, "yemek_adi": "Cosmopolitan", "kalori_kcal": 150},
    {"id": 551, "yemek_adi": "Martini", "kalori_kcal": 210},
    {"id": 552, "yemek_adi": "Daiquiri", "kalori_kcal": 180},
    {"id": 553, "yemek_adi": "Negroni", "kalori_kcal": 200},
    {"id": 554, "yemek_adi": "Espresso Martini", "kalori_kcal": 250},
    {"id": 555, "yemek_adi": "Old Fashioned", "kalori_kcal": 155},
    {"id": 556, "yemek_adi": "Manhattan", "kalori_kcal": 160},
    {"id": 557, "yemek_adi": "Grog", "kalori_kcal": 220},
    {"id": 558, "yemek_adi": "Toddy", "kalori_kcal": 180},
    {"id": 559, "yemek_adi": "Mulled Wine", "kalori_kcal": 250},
    {"id": 560, "yemek_adi": "Hot Buttered Rum", "kalori_kcal": 350},
    {"id": 561, "yemek_adi": "Eggnog", "kalori_kcal": 340},
    {"id": 562, "yemek_adi": "Kombucha", "kalori_kcal": 30},
    {"id": 563, "yemek_adi": "Peynir Helvası", "kalori_kcal": 420},
    {"id": 564, "yemek_adi": "Höşmerim", "kalori_kcal": 380},
    {"id": 565, "yemek_adi": "Tahin Helvası", "kalori_kcal": 510},
    {"id": 566, "yemek_adi": "Yaz Helvası", "kalori_kcal": 450},
    {"id": 567, "yemek_adi": "Koz Helva", "kalori_kcal": 480},
    {"id": 568, "yemek_adi": "Kağıt Helva", "kalori_kcal": 250},
    {"id": 569, "yemek_adi": "Saray Helvası", "kalori_kcal": 520},
    {"id": 570, "yemek_adi": "Un Helvası", "kalori_kcal": 450},
    {"id": 571, "yemek_adi": "Kudret Narı", "kalori_kcal": 17},
    {"id": 572, "yemek_adi": "Semizotu (Çiğ)", "kalori_kcal": 15},
    {"id": 573, "yemek_adi": "Roka (Çiğ)", "kalori_kcal": 25},
    {"id": 574, "yemek_adi": "Tere (Çiğ)", "kalori_kcal": 32},
    {"id": 575, "yemek_adi": "Dereotu (Çiğ)", "kalori_kcal": 43},
    {"id": 576, "yemek_adi": "Maydanoz (Çiğ)", "kalori_kcal": 36},
    {"id": 577, "yemek_adi": "Nane (Çiğ)", "kalori_kcal": 70},
    {"id": 578, "yemek_adi": "Fesleğen (Çiğ)", "kalori_kcal": 23},
    {"id": 579, "yemek_adi": "Reyhan (Çiğ)", "kalori_kcal": 23},
    {"id": 580, "yemek_adi": "Kuzu Kulağı", "kalori_kcal": 22},
    {"id": 581, "yemek_adi": "Turp", "kalori_kcal": 16},
    {"id": 582, "yemek_adi": "Pancar", "kalori_kcal": 43},
    {"id": 583, "yemek_adi": "Şalgam (Sebze)", "kalori_kcal": 28},
    {"id": 584, "yemek_adi": "Yer Elması", "kalori_kcal": 73},
    {"id": 585, "yemek_adi": "Zencefil (Çiğ)", "kalori_kcal": 80},
    {"id": 586, "yemek_adi": "Zerdeçal (Çiğ)", "kalori_kcal": 60},
    {"id": 587, "yemek_adi": "Sarımsak", "kalori_kcal": 149},
    {"id": 588, "yemek_adi": "Soğan", "kalori_kcal": 40},
    {"id": 589, "yemek_adi": "Taze Soğan", "kalori_kcal": 32},
    {"id": 590, "yemek_adi": "Pırasa (Çiğ)", "kalori_kcal": 61},
    {"id": 591, "yemek_adi": "Karnabahar (Çiğ)", "kalori_kcal": 25},
    {"id": 592, "yemek_adi": "Brokoli (Çiğ)", "kalori_kcal": 34},
    {"id": 593, "yemek_adi": "Lahana (Çiğ)", "kalori_kcal": 25},
    {"id": 594, "yemek_adi": "Kırmızı Lahana", "kalori_kcal": 31},
    {"id": 595, "yemek_adi": "Brüksel Lahanası", "kalori_kcal": 43},
    {"id": 596, "yemek_adi": "Kale", "kalori_kcal": 49},
    {"id": 597, "yemek_adi": "Pazı", "kalori_kcal": 19},
    {"id": 598, "yemek_adi": "Ispanak (Çiğ)", "kalori_kcal": 23},
    {"id": 599, "yemek_adi": "Ebegümeci", "kalori_kcal": 40},
    {"id": 600, "yemek_adi": "Isırgan Otu", "kalori_kcal": 42},
    {"id": 601, "yemek_adi": "Havuç", "kalori_kcal": 41},
    {"id": 602, "yemek_adi": "Salatalık", "kalori_kcal": 15},
    {"id": 603, "yemek_adi": "Domates", "kalori_kcal": 18},
    {"id": 604, "yemek_adi": "Biber (Tatlı)", "kalori_kcal": 20},
    {"id": 605, "yemek_adi": "Biber (Acı)", "kalori_kcal": 40},
    {"id": 606, "yemek_adi": "Patlıcan", "kalori_kcal": 25},
    {"id": 607, "yemek_adi": "Kabak", "kalori_kcal": 17},
    {"id": 608, "yemek_adi": "Bal Kabağı", "kalori_kcal": 26},
    {"id": 609, "yemek_adi": "Mantar (Kültür)", "kalori_kcal": 22},
    {"id": 610, "yemek_adi": "İstiridye Mantarı", "kalori_kcal": 33},
    {"id": 611, "yemek_adi": "Trüf Mantarı", "kalori_kcal": 284},
    {"id": 612, "yemek_adi": "Porçini Mantarı", "kalori_kcal": 26},
    {"id": 613, "yemek_adi": "Kuzu Göbeği Mantarı", "kalori_kcal": 31},
    {"id": 614, "yemek_adi": "Bamya (Çiğ)", "kalori_kcal": 33},
    {"id": 615, "yemek_adi": "Bezelye", "kalori_kcal": 81},
    {"id": 616, "yemek_adi": "Taze Fasulye", "kalori_kcal": 31},
    {"id": 617, "yemek_adi": "Bakla", "kalori_kcal": 88},
    {"id": 618, "yemek_adi": "Börülce", "kalori_kcal": 116},
    {"id": 619, "yemek_adi": "Soya Fasulyesi", "kalori_kcal": 446},
    {"id": 620, "yemek_adi": "Maş Fasulyesi", "kalori_kcal": 347},
    {"id": 621, "yemek_adi": "Pirinç (Beyaz)", "kalori_kcal": 365},
    {"id": 622, "yemek_adi": "Pirinç (Basmati)", "kalori_kcal": 350},
    {"id": 623, "yemek_adi": "Pirinç (Yasmin)", "kalori_kcal": 355},
    {"id": 624, "yemek_adi": "Pirinç (Siyah)", "kalori_kcal": 335},
    {"id": 625, "yemek_adi": "Pirinç (Vahşi)", "kalori_kcal": 357},
    {"id": 626, "yemek_adi": "Bulgur", "kalori_kcal": 342},
    {"id": 627, "yemek_adi": "Kinoa", "kalori_kcal": 368},
    {"id": 628, "yemek_adi": "Karabuğday", "kalori_kcal": 343},
    {"id": 629, "yemek_adi": "Kuskus", "kalori_kcal": 376},
    {"id": 630, "yemek_adi": "İrmik", "kalori_kcal": 360},
    {"id": 631, "yemek_adi": "Mısır Unu", "kalori_kcal": 361},
    {"id": 632, "yemek_adi": "Buğday Unu", "kalori_kcal": 364},
    {"id": 633, "yemek_adi": "Tam Buğday Unu", "kalori_kcal": 339},
    {"id": 634, "yemek_adi": "Çavdar Unu", "kalori_kcal": 338},
    {"id": 635, "yemek_adi": "Yulaf Unu", "kalori_kcal": 404},
    {"id": 636, "yemek_adi": "Nohut Unu", "kalori_kcal": 387},
    {"id": 637, "yemek_adi": "Badem Unu", "kalori_kcal": 590},
    {"id": 638, "yemek_adi": "Hindistan Cevizi Unu", "kalori_kcal": 443},
    {"id": 639, "yemek_adi": "Nişasta (Mısır)", "kalori_kcal": 381},
    {"id": 640, "yemek_adi": "Nişasta (Buğday)", "kalori_kcal": 351},
    {"id": 641, "yemek_adi": "Pudra Şekeri", "kalori_kcal": 389},
    {"id": 642, "yemek_adi": "Esmer Şeker", "kalori_kcal": 380},
    {"id": 643, "yemek_adi": "Stevia", "kalori_kcal": 0},
    {"id": 644, "yemek_adi": "Eritritol", "kalori_kcal": 20},
    {"id": 645, "yemek_adi": "Akçaağaç Şurubu", "kalori_kcal": 260},
    {"id": 646, "yemek_adi": "Agave Şurubu", "kalori_kcal": 310},
    {"id": 647, "yemek_adi": "Mısır Şurubu", "kalori_kcal": 286},
    {"id": 648, "yemek_adi": "Glikoz", "kalori_kcal": 340},
    {"id": 649, "yemek_adi": "Fruktoz", "kalori_kcal": 368},
    {"id": 650, "yemek_adi": "Laktoz", "kalori_kcal": 380},
    {"id": 651, "yemek_adi": "Tereyağı (Tuzsuz)", "kalori_kcal": 717},
    {"id": 652, "yemek_adi": "Ghee (Sade Yağ)", "kalori_kcal": 900},
    {"id": 653, "yemek_adi": "Zeytinyağı", "kalori_kcal": 884},
    {"id": 654, "yemek_adi": "Ayçiçek Yağı", "kalori_kcal": 884},
    {"id": 655, "yemek_adi": "Mısırözü Yağı", "kalori_kcal": 884},
    {"id": 656, "yemek_adi": "Fındık Yağı", "kalori_kcal": 884},
    {"id": 657, "yemek_adi": "Kanola Yağı", "kalori_kcal": 884},
    {"id": 658, "yemek_adi": "Hindistan Cevizi Yağı", "kalori_kcal": 862},
    {"id": 659, "yemek_adi": "Susam Yağı", "kalori_kcal": 884},
    {"id": 660, "yemek_adi": "Avokado Yağı", "kalori_kcal": 884},
    {"id": 661, "yemek_adi": "Ceviz Yağı", "kalori_kcal": 884},
    {"id": 662, "yemek_adi": "Keten Tohumu Yağı", "kalori_kcal": 884},
    {"id": 663, "yemek_adi": "İç Yağı", "kalori_kcal": 902},
    {"id": 664, "yemek_adi": "Kuyruk Yağı", "kalori_kcal": 850},
    {"id": 665, "yemek_adi": "Margarin", "kalori_kcal": 717},
    {"id": 666, "yemek_adi": "Domuz Yağı (Lard)", "kalori_kcal": 902},
    {"id": 667, "yemek_adi": "Ördek Yağı", "kalori_kcal": 882},
    {"id": 668, "yemek_adi": "Kakao Yağı", "kalori_kcal": 884},
    {"id": 669, "yemek_adi": "Palmiye Yağı", "kalori_kcal": 884},
    {"id": 670, "yemek_adi": "Kalamar Izgara", "kalori_kcal": 175},
    {"id": 671, "yemek_adi": "Ahtapot Izgara", "kalori_kcal": 164},
    {"id": 672, "yemek_adi": "Istakoz", "kalori_kcal": 89},
    {"id": 673, "yemek_adi": "Yengeç", "kalori_kcal": 97},
    {"id": 674, "yemek_adi": "İstiridye", "kalori_kcal": 81},
    {"id": 675, "yemek_adi": "Deniz Tarağı", "kalori_kcal": 111},
    {"id": 676, "yemek_adi": "Sübye", "kalori_kcal": 79},
    {"id": 677, "yemek_adi": "Karides Tava", "kalori_kcal": 280},
    {"id": 678, "yemek_adi": "Yılan Balığı", "kalori_kcal": 236},
    {"id": 679, "yemek_adi": "Kalkan Balığı", "kalori_kcal": 122},
    {"id": 680, "yemek_adi": "Dülger Balığı", "kalori_kcal": 95},
    {"id": 681, "yemek_adi": "Barbunya Balığı", "kalori_kcal": 117},
    {"id": 682, "yemek_adi": "Tekir Balığı", "kalori_kcal": 110},
    {"id": 683, "yemek_adi": "Mezgit", "kalori_kcal": 90},
    {"id": 684, "yemek_adi": "Palamut Izgara", "kalori_kcal": 210},
    {"id": 685, "yemek_adi": "Lüfer Izgara", "kalori_kcal": 180},
    {"id": 686, "yemek_adi": "Sardalya Tava", "kalori_kcal": 280},
    {"id": 687, "yemek_adi": "Uskumru Izgara", "kalori_kcal": 260},
    {"id": 688, "yemek_adi": "Kefal", "kalori_kcal": 117},
    {"id": 689, "yemek_adi": "Sazan", "kalori_kcal": 127},
    {"id": 690, "yemek_adi": "Yayın Balığı", "kalori_kcal": 119},
    {"id": 691, "yemek_adi": "Alabalık Izgara", "kalori_kcal": 190},
    {"id": 692, "yemek_adi": "Ton Balığı (Taze)", "kalori_kcal": 144},
    {"id": 693, "yemek_adi": "Ton Balığı (Konserve)", "kalori_kcal": 186},
    {"id": 694, "yemek_adi": "Havyar", "kalori_kcal": 264},
    {"id": 695, "yemek_adi": "Suşi (Maki)", "kalori_kcal": 45},
    {"id": 696, "yemek_adi": "Suşi (Nigiri)", "kalori_kcal": 55},
    {"id": 697, "yemek_adi": "Suşi (Sashimi)", "kalori_kcal": 35},
    {"id": 698, "yemek_adi": "California Roll", "kalori_kcal": 65},
    {"id": 699, "yemek_adi": "Tempura karides", "kalori_kcal": 120},
    {"id": 700, "yemek_adi": "Miso Çorbası", "kalori_kcal": 40},
    {"id": 701, "yemek_adi": "Ramen", "kalori_kcal": 450},
    {"id": 702, "yemek_adi": "Udon MaKarna", "kalori_kcal": 320},
    {"id": 703, "yemek_adi": "Pad Thai", "kalori_kcal": 650},
    {"id": 704, "yemek_adi": "Spring Roll", "kalori_kcal": 150},
    {"id": 705, "yemek_adi": "Dumpling", "kalori_kcal": 60},
    {"id": 706, "yemek_adi": "Kimchi", "kalori_kcal": 15},
    {"id": 707, "yemek_adi": "Tavuk Teriyaki", "kalori_kcal": 350},
    {"id": 708, "yemek_adi": "Etli Noodle", "kalori_kcal": 480},
    {"id": 709, "yemek_adi": "Sebzeli Noodle", "kalori_kcal": 380},
    {"id": 710, "yemek_adi": "Pekin Ördeği", "kalori_kcal": 680},
    {"id": 711, "yemek_adi": "Kung Pao Tavuk", "kalori_kcal": 450},
    {"id": 712, "yemek_adi": "Tatlı Ekşi Soslu Tavuk", "kalori_kcal": 550},
    {"id": 713, "yemek_adi": "Acılı Ekşili Çorba", "kalori_kcal": 120},
    {"id": 714, "yemek_adi": "Wonton Çorbası", "kalori_kcal": 180},
    {"id": 715, "yemek_adi": "Biryani", "kalori_kcal": 650},
    {"id": 716, "yemek_adi": "Tandoori Tavuk", "kalori_kcal": 320},
    {"id": 717, "yemek_adi": "Chicken Tikka Masala", "kalori_kcal": 580},
    {"id": 718, "yemek_adi": "Butter Chicken", "kalori_kcal": 620},
    {"id": 719, "yemek_adi": "Naan Ekmeği", "kalori_kcal": 280},
    {"id": 720, "yemek_adi": "Samosa", "kalori_kcal": 250},
    {"id": 721, "yemek_adi": "Dal Makhani", "kalori_kcal": 380},
    {"id": 722, "yemek_adi": "Palak Paneer", "kalori_kcal": 350},
    {"id": 723, "yemek_adi": "Gözleme (Kıymalı)", "kalori_kcal": 480},
    {"id": 724, "yemek_adi": "Gözleme (Karışık)", "kalori_kcal": 550},
    {"id": 725, "yemek_adi": "Kıymalı Yumurtalı Pide", "kalori_kcal": 650},
    {"id": 726, "yemek_adi": "Sucuklu Pide", "kalori_kcal": 680},
    {"id": 727, "yemek_adi": "Pastırmalı Pide", "kalori_kcal": 650},
    {"id": 728, "yemek_adi": "Kavurmalı Pide", "kalori_kcal": 720},
    {"id": 729, "yemek_adi": "Peynirli Pide (Kapalı)", "kalori_kcal": 550},
    {"id": 730, "yemek_adi": "Kıymalı Pide (Kapalı)", "kalori_kcal": 580},
    {"id": 731, "yemek_adi": "Cantık", "kalori_kcal": 350},
    {"id": 732, "yemek_adi": "Görele Pidesi", "kalori_kcal": 650},
    {"id": 733, "yemek_adi": "Bafra Pidesi", "kalori_kcal": 620},
    {"id": 734, "yemek_adi": "Samsun Pidesi", "kalori_kcal": 620},
    {"id": 735, "yemek_adi": "Yağlı (Sivas)", "kalori_kcal": 450},
    {"id": 736, "yemek_adi": "Kömbe (Peynirli)", "kalori_kcal": 480},
    {"id": 737, "yemek_adi": "Kömbe (Etli)", "kalori_kcal": 550},
    {"id": 738, "yemek_adi": "Sıkma (Peynirli Zeytinli)", "kalori_kcal": 410},
    {"id": 739, "yemek_adi": "Tandır Ekmeği", "kalori_kcal": 280},
    {"id": 740, "yemek_adi": "Fırın Makarna (Peynirli)", "kalori_kcal": 450},
    {"id": 741, "yemek_adi": "Fırın Makarna (Kıymalı)", "kalori_kcal": 520},
    {"id": 742, "yemek_adi": "Sebze Graten", "kalori_kcal": 350},
    {"id": 743, "yemek_adi": "Patates Graten", "kalori_kcal": 420},
    {"id": 744, "yemek_adi": "Karnabahar Graten", "kalori_kcal": 320},
    {"id": 745, "yemek_adi": "Brokoli Graten", "kalori_kcal": 310},
    {"id": 746, "yemek_adi": "Mantar Graten", "kalori_kcal": 340},
    {"id": 747, "yemek_adi": "Tavuklu Mantar Graten", "kalori_kcal": 480},
    {"id": 748, "yemek_adi": "Deniz Mahsülleri Graten", "kalori_kcal": 450},
    {"id": 749, "yemek_adi": "Kıymalı Karnabahar", "kalori_kcal": 280},
    {"id": 750, "yemek_adi": "Kıymalı Ispanak", "kalori_kcal": 240},
    {"id": 751, "yemek_adi": "Kıymalı Kabak", "kalori_kcal": 220},
    {"id": 752, "yemek_adi": "Kıymalı Patates", "kalori_kcal": 350},
    {"id": 753, "yemek_adi": "Kıymalı Bezelye", "kalori_kcal": 280},
    {"id": 754, "yemek_adi": "Kıymalı Taze Fasulye", "kalori_kcal": 260},
    {"id": 755, "yemek_adi": "Kıymalı Bamya", "kalori_kcal": 210},
    {"id": 756, "yemek_adi": "Zeytinyağlı Bakla", "kalori_kcal": 150},
    {"id": 757, "yemek_adi": "Zeytinyağlı Yer Elması", "kalori_kcal": 120},
    {"id": 758, "yemek_adi": "Zeytinyağlı Kestane Kabağı", "kalori_kcal": 180},
    {"id": 759, "yemek_adi": "Zeytinyağlı Mantar", "kalori_kcal": 110},
    {"id": 760, "yemek_adi": "Zeytinyağlı Enginar Dolması", "kalori_kcal": 220},
    {"id": 761, "yemek_adi": "Zeytinyağlı Soğan Dolması", "kalori_kcal": 190},
    {"id": 762, "yemek_adi": "Zeytinyağlı Domates Dolması", "kalori_kcal": 160},
    {"id": 763, "yemek_adi": "Zeytinyağlı Biber Dolması", "kalori_kcal": 180},
    {"id": 764, "yemek_adi": "Zeytinyağlı Kabak Dolması", "kalori_kcal": 150},
    {"id": 765, "yemek_adi": "Zeytinyağlı Patlıcan Dolması", "kalori_kcal": 170},
    {"id": 766, "yemek_adi": "Etli Lahana Sarması", "kalori_kcal": 240},
    {"id": 767, "yemek_adi": "Etli Yaprak Sarması", "kalori_kcal": 250},
    {"id": 768, "yemek_adi": "Etli Pazı Sarması", "kalori_kcal": 220},
    {"id": 769, "yemek_adi": "Zeytinyağlı Lahana Sarması", "kalori_kcal": 190},
    {"id": 770, "yemek_adi": "Zeytinyağlı Pazı Sarması", "kalori_kcal": 170},
    {"id": 771, "yemek_adi": "Kara Lahana Sarması", "kalori_kcal": 210},
    {"id": 772, "yemek_adi": "Etli Kara Lahana Sarması", "kalori_kcal": 260},
    {"id": 773, "yemek_adi": "Kara Lahana Çorbası", "kalori_kcal": 150},
    {"id": 774, "yemek_adi": "Mısır Çorbası", "kalori_kcal": 180},
    {"id": 775, "yemek_adi": "Balık Çorbası", "kalori_kcal": 120},
    {"id": 776, "yemek_adi": "Sebze Çorbası", "kalori_kcal": 90},
    {"id": 777, "yemek_adi": "Brokoli Çorbası", "kalori_kcal": 110},
    {"id": 778, "yemek_adi": "Karnabahar Çorbası", "kalori_kcal": 100},
    {"id": 779, "yemek_adi": "Maden Suyu (Meyveli)", "kalori_kcal": 80},
    {"id": 780, "yemek_adi": "Buzlu Çay (Limonlu)", "kalori_kcal": 90},
    {"id": 781, "yemek_adi": "Buzlu Çay (Şeftalili)", "kalori_kcal": 90},
    {"id": 782, "yemek_adi": "Buzlu Çay (Mango)", "kalori_kcal": 95},
    {"id": 783, "yemek_adi": "Buzlu Kahve (Sade)", "kalori_kcal": 5},
    {"id": 784, "yemek_adi": "Buzlu Kahve (Sütlü)", "kalori_kcal": 80},
    {"id": 785, "yemek_adi": "Frappe", "kalori_kcal": 180},
    {"id": 786, "yemek_adi": "Affogato", "kalori_kcal": 220},
    {"id": 787, "yemek_adi": "Espresso Tonic", "kalori_kcal": 130},
    {"id": 788, "yemek_adi": "Soğuk Demleme Kahve", "kalori_kcal": 2},
    {"id": 789, "yemek_adi": "Karamel Macchiato", "kalori_kcal": 320},
    {"id": 790, "yemek_adi": "Flat White", "kalori_kcal": 110},
    {"id": 791, "yemek_adi": "Cortado", "kalori_kcal": 60},
    {"id": 792, "yemek_adi": "V60 Filtre Kahve", "kalori_kcal": 2},
    {"id": 793, "yemek_adi": "Chemex Filtre Kahve", "kalori_kcal": 2},
    {"id": 794, "yemek_adi": "Syphon Filtre Kahve", "kalori_kcal": 2},
    {"id": 795, "yemek_adi": "AeroPress Kahve", "kalori_kcal": 2},
    {"id": 796, "yemek_adi": "Moka Pot Kahve", "kalori_kcal": 5},
    {"id": 797, "yemek_adi": "Kakao (Toz)", "kalori_kcal": 228},
    {"id": 798, "yemek_adi": "Sıcak Su", "kalori_kcal": 0},
    {"id": 799, "yemek_adi": "Kar Karışımı (Buzlu)", "kalori_kcal": 150},
    {"id": 800, "yemek_adi": "Dondurmalı Pasta", "kalori_kcal": 450},
    {"id": 801, "yemek_adi": "Vişneli Ekmek Kadayıfı", "kalori_kcal": 420},
    {"id": 802, "yemek_adi": "Peynir Tatlısı", "kalori_kcal": 280},
    {"id": 803, "yemek_adi": "Kemalpaşa Tatlısı", "kalori_kcal": 80},
    {"id": 804, "yemek_adi": "Şambali Tatlısı", "kalori_kcal": 350},
    {"id": 805, "yemek_adi": "Yassı Kadayıf", "kalori_kcal": 320},
    {"id": 806, "yemek_adi": "Ekmek Kadayıfı (Sade)", "kalori_kcal": 350},
    {"id": 807, "yemek_adi": "Tel Kadayıf", "kalori_kcal": 380},
    {"id": 808, "yemek_adi": "Burma Kadayıf", "kalori_kcal": 450},
    {"id": 809, "yemek_adi": "Kadayıf Dolması", "kalori_kcal": 420},
    {"id": 810, "yemek_adi": "Sütlü Kadayıf", "kalori_kcal": 320},
    {"id": 811, "yemek_adi": "Muhallebili Kadayıf", "kalori_kcal": 340},
    {"id": 812, "yemek_adi": "Paşa Sarması", "kalori_kcal": 280},
    {"id": 813, "yemek_adi": "Sultan Sarması", "kalori_kcal": 290},
    {"id": 814, "yemek_adi": "Vezir Parmağı", "kalori_kcal": 260},
    {"id": 815, "yemek_adi": "Hanım Göbeği", "kalori_kcal": 270},
    {"id": 816, "yemek_adi": "Dilber Dudağı", "kalori_kcal": 310},
    {"id": 817, "yemek_adi": "Gül Tatlısı", "kalori_kcal": 280},
    {"id": 818, "yemek_adi": "Kalburabastı", "kalori_kcal": 320},
    {"id": 819, "yemek_adi": "Hira Tatlısı", "kalori_kcal": 290},
    {"id": 820, "yemek_adi": "İrmik Tatlısı (Sütlü)", "kalori_kcal": 210},
    {"id": 821, "yemek_adi": "Magnolia (Çilekli)", "kalori_kcal": 350},
    {"id": 822, "yemek_adi": "Magnolia (Muzlu)", "kalori_kcal": 360},
    {"id": 823, "yemek_adi": "Magnolia (Oreo)", "kalori_kcal": 420},
    {"id": 824, "yemek_adi": "Profiterol (Porsiyon)", "kalori_kcal": 380},
    {"id": 825, "yemek_adi": "Ekler (Büyük)", "kalori_kcal": 250},
    {"id": 826, "yemek_adi": "Ekler (Küçük)", "kalori_kcal": 120},
    {"id": 827, "yemek_adi": "Kedi Dili Tatlısı", "kalori_kcal": 240},
    {"id": 828, "yemek_adi": "Bisküvili Pasta", "kalori_kcal": 280},
    {"id": 829, "yemek_adi": "Kıbrıs Tatlısı", "kalori_kcal": 350},
    {"id": 830, "yemek_adi": "Tavuk Göğsü (Kazandibi)", "kalori_kcal": 220},
    {"id": 831, "yemek_adi": "Supa (Sütlü Tatlı)", "kalori_kcal": 210},
    {"id": 832, "yemek_adi": "Pelte", "kalori_kcal": 150},
    {"id": 833, "yemek_adi": "Su Muhallebisi", "kalori_kcal": 140},
    {"id": 834, "yemek_adi": "Sararay Muhallebisi", "kalori_kcal": 250},
    {"id": 835, "yemek_adi": "Karamelli Muhallebi", "kalori_kcal": 260},
    {"id": 836, "yemek_adi": "Sakızlı Muhallebi", "kalori_kcal": 230},
    {"id": 837, "yemek_adi": "Vişneli Muhallebi", "kalori_kcal": 240},
    {"id": 838, "yemek_adi": "Supangle (Kekli)", "kalori_kcal": 310},
    {"id": 839, "yemek_adi": "Profiterol (Pasta)", "kalori_kcal": 450},
    {"id": 840, "yemek_adi": "Karaorman Pastası", "kalori_kcal": 520},
    {"id": 841, "yemek_adi": "Alman Pastası", "kalori_kcal": 380},
    {"id": 842, "yemek_adi": "Köstebek Pasta", "kalori_kcal": 420},
    {"id": 843, "yemek_adi": "Rulo Pasta (Muzlu)", "kalori_kcal": 310},
    {"id": 844, "yemek_adi": "Rulo Pasta (Çikolatalı)", "kalori_kcal": 340},
    {"id": 845, "yemek_adi": "Piyano Kek", "kalori_kcal": 290},
    {"id": 846, "yemek_adi": "Ağlayan Pasta", "kalori_kcal": 380},
    {"id": 847, "yemek_adi": "Gelin Çantası", "kalori_kcal": 220},
    {"id": 848, "yemek_adi": "Gelin Pastası", "kalori_kcal": 280},
    {"id": 849, "yemek_adi": "İspanyol Keki", "kalori_kcal": 350},
    {"id": 850, "yemek_adi": "Churros", "kalori_kcal": 450},
    {"id": 851, "yemek_adi": "Donut (Glazürlü)", "kalori_kcal": 380},
    {"id": 852, "yemek_adi": "Donut (Çikolata Dolgulu)", "kalori_kcal": 450},
    {"id": 853, "yemek_adi": "Donut (Meyve Dolgulu)", "kalori_kcal": 420},
    {"id": 854, "yemek_adi": "Berliner", "kalori_kcal": 380},
    {"id": 855, "yemek_adi": "Kruvasan (Çikolatalı)", "kalori_kcal": 520},
    {"id": 856, "yemek_adi": "Kruvasan (Peynirli)", "kalori_kcal": 450},
    {"id": 857, "yemek_adi": "Kruvasan (Sade)", "kalori_kcal": 410},
    {"id": 858, "yemek_adi": "Paskalya Çöreği", "kalori_kcal": 350},
    {"id": 859, "yemek_adi": "Ay Çöreği", "kalori_kcal": 420},
    {"id": 860, "yemek_adi": "Tahinli Çörek", "kalori_kcal": 480},
    {"id": 861, "yemek_adi": "Nokul", "kalori_kcal": 450},
    {"id": 862, "yemek_adi": "Haşhaşlı Çörek", "kalori_kcal": 480},
    {"id": 863, "yemek_adi": "Cevizli Çörek", "kalori_kcal": 510},
    {"id": 864, "yemek_adi": "Kuru Pasta (Tuzlu)", "kalori_kcal": 450},
    {"id": 865, "yemek_adi": "Kuru Pasta (Tatlı)", "kalori_kcal": 480},
    {"id": 866, "yemek_adi": "Kavala Kurabiyesi", "kalori_kcal": 520},
    {"id": 867, "yemek_adi": "Un Kurabiyesi", "kalori_kcal": 480},
    {"id": 868, "yemek_adi": "Elmalı Kurabiye", "kalori_kcal": 350},
    {"id": 869, "yemek_adi": "Mantar Kurabiye", "kalori_kcal": 320},
    {"id": 870, "yemek_adi": "Damla Çikolatalı Kurabiye", "kalori_kcal": 450},
    {"id": 871, "yemek_adi": "Perişan Kurabiye", "kalori_kcal": 380},
    {"id": 872, "yemek_adi": "Tırtıl Kurabiye", "kalori_kcal": 310},
    {"id": 873, "yemek_adi": "Starbucks Kurabiyesi", "kalori_kcal": 520},
    {"id": 874, "yemek_adi": "İzmir Bombası", "kalori_kcal": 450},
    {"id": 875, "yemek_adi": "Atom Kurabiye", "kalori_kcal": 480},
    {"id": 876, "yemek_adi": "Zencefilli Kurabiye", "kalori_kcal": 350},
    {"id": 877, "yemek_adi": "Tarçınlı Kurabiye", "kalori_kcal": 340},
    {"id": 878, "yemek_adi": "Limonlu Kurabiye", "kalori_kcal": 320},
    {"id": 879, "yemek_adi": "Tuzlu Kurabiye", "kalori_kcal": 420},
    {"id": 880, "yemek_adi": "Susamlı Kurabiye", "kalori_kcal": 450},
    {"id": 881, "yemek_adi": "Çörek Otlu Kurabiye", "kalori_kcal": 430},
    {"id": 882, "yemek_adi": "Peynirli Kurabiye", "kalori_kcal": 410},
    {"id": 883, "yemek_adi": "Bebek Bisküvisi", "kalori_kcal": 440},
    {"id": 884, "yemek_adi": "Yulaflı Bisküvi", "kalori_kcal": 450},
    {"id": 885, "yemek_adi": "Tam Buğdaylı Bisküvi", "kalori_kcal": 430},
    {"id": 886, "yemek_adi": "Kraker (Baharatlı)", "kalori_kcal": 480},
    {"id": 887, "yemek_adi": "Kraker (Peynirli)", "kalori_kcal": 490},
    {"id": 888, "yemek_adi": "Kraker (Susamlı)", "kalori_kcal": 510},
    {"id": 889, "yemek_adi": "Kraker (Çörek Otlu)", "kalori_kcal": 500},
    {"id": 890, "yemek_adi": "Kraker (Balıklı)", "kalori_kcal": 460},
    {"id": 891, "yemek_adi": "Kraker (Çubuk)", "kalori_kcal": 410},
    {"id": 892, "yemek_adi": "Mısır Patlağı (Tuzlu)", "kalori_kcal": 380},
    {"id": 893, "yemek_adi": "Mısır Patlağı (Karamelli)", "kalori_kcal": 450},
    {"id": 894, "yemek_adi": "Mısır Patlağı (Peynirli)", "kalori_kcal": 420},
    {"id": 895, "yemek_adi": "Patates Cipsi (Baharatlı)", "kalori_kcal": 540},
    {"id": 896, "yemek_adi": "Patates Cipsi (Ketçaplı)", "kalori_kcal": 530},
    {"id": 897, "yemek_adi": "Patates Cipsi (Soğanlı)", "kalori_kcal": 550},
    {"id": 898, "yemek_adi": "Mısır Cipsi (Baharatlı)", "kalori_kcal": 510},
    {"id": 899, "yemek_adi": "Mısır Cipsi (Peynirli)", "kalori_kcal": 520},
    {"id": 900, "yemek_adi": "Mısır Cipsi (Taco)", "kalori_kcal": 530},
    {"id": 901, "yemek_adi": "Draje Çikolata", "kalori_kcal": 480},
    {"id": 902, "yemek_adi": "Bonibon", "kalori_kcal": 470},
    {"id": 903, "yemek_adi": "Jelibon (Meyveli)", "kalori_kcal": 340},
    {"id": 904, "yemek_adi": "Jelibon (Ekşi)", "kalori_kcal": 350},
    {"id": 905, "yemek_adi": "Lolipop (Meyveli)", "kalori_kcal": 390},
    {"id": 906, "yemek_adi": "Lolipop (Sütlü)", "kalori_kcal": 410},
    {"id": 907, "yemek_adi": "Pamuk Şeker", "kalori_kcal": 390},
    {"id": 908, "yemek_adi": "Elma Şekeri", "kalori_kcal": 250},
    {"id": 909, "yemek_adi": "Macun Şekeri", "kalori_kcal": 380},
    {"id": 910, "yemek_adi": "Akide Şekeri", "kalori_kcal": 390},
    {"id": 911, "yemek_adi": "Naneli Şeker", "kalori_kcal": 390},
    {"id": 912, "yemek_adi": "Damla Sakızlı Şeker", "kalori_kcal": 390},
    {"id": 913, "yemek_adi": "Karamelli Şeker", "kalori_kcal": 410},
    {"id": 914, "yemek_adi": "Meyveli Şeker", "kalori_kcal": 390},
    {"id": 915, "yemek_adi": "Sert Şeker", "kalori_kcal": 390},
    {"id": 916, "yemek_adi": "Yumuşak Şeker", "kalori_kcal": 350},
    {"id": 917, "yemek_adi": "Toffee Şeker", "kalori_kcal": 420},
    {"id": 918, "yemek_adi": "Fudge Şeker", "kalori_kcal": 450},
    {"id": 919, "yemek_adi": "Meyveli Sakız", "kalori_kcal": 5},
    {"id": 920, "yemek_adi": "Naneli Sakız", "kalori_kcal": 5},
    {"id": 921, "yemek_adi": "Damla Sakızlı Sakız", "kalori_kcal": 5},
    {"id": 922, "yemek_adi": "Balonlu Sakız", "kalori_kcal": 10},
    {"id": 923, "yemek_adi": "Çikolatalı Bar", "kalori_kcal": 520},
    {"id": 924, "yemek_adi": "Karamelli Bar", "kalori_kcal": 510},
    {"id": 925, "yemek_adi": "Fıstıklı Bar", "kalori_kcal": 540},
    {"id": 926, "yemek_adi": "Fındıklı Bar", "kalori_kcal": 530},
    {"id": 927, "yemek_adi": "Bisküvili Bar", "kalori_kcal": 480},
    {"id": 928, "yemek_adi": "Gofretli Bar", "kalori_kcal": 490},
    {"id": 929, "yemek_adi": "Hindistan Cevizli Bar", "kalori_kcal": 470},
    {"id": 930, "yemek_adi": "Meyveli Bar", "kalori_kcal": 350},
    {"id": 931, "yemek_adi": "Yulaflı Bar", "kalori_kcal": 380},
    {"id": 932, "yemek_adi": "Proteinli Bar", "kalori_kcal": 400},
    {"id": 933, "yemek_adi": "Diyet Bar", "kalori_kcal": 250},
    {"id": 934, "yemek_adi": "Enerji Barı", "kalori_kcal": 420},
    {"id": 935, "yemek_adi": "Granola Bar", "kalori_kcal": 380},
    {"id": 936, "yemek_adi": "Müsli Bar", "kalori_kcal": 350},
    {"id": 937, "yemek_adi": "Kuru Meyveli Bar", "kalori_kcal": 320},
    {"id": 938, "yemek_adi": "Kuru Yemişli Bar", "kalori_kcal": 450},
    {"id": 939, "yemek_adi": "Çikolata Soslu Bar", "kalori_kcal": 480},
    {"id": 940, "yemek_adi": "Beyaz Çikolatalı Bar", "kalori_kcal": 490},
    {"id": 941, "yemek_adi": "Bitter Çikolatalı Bar", "kalori_kcal": 470},
    {"id": 942, "yemek_adi": "Sütlü Çikolatalı Bar", "kalori_kcal": 480},
    {"id": 943, "yemek_adi": "Meyveli Jöle", "kalori_kcal": 120},
    {"id": 944, "yemek_adi": "Çilekli Jöle", "kalori_kcal": 120},
    {"id": 945, "yemek_adi": "Vişneli Jöle", "kalori_kcal": 120},
    {"id": 946, "yemek_adi": "Limonlu Jöle", "kalori_kcal": 120},
    {"id": 947, "yemek_adi": "Portakallı Jöle", "kalori_kcal": 120},
    {"id": 948, "yemek_adi": "Ananaslı Jöle", "kalori_kcal": 120},
    {"id": 949, "yemek_adi": "Muzlu Jöle", "kalori_kcal": 120},
    {"id": 950, "yemek_adi": "Karışık Meyveli Jöle", "kalori_kcal": 120},
    {"id": 951, "yemek_adi": "Dondurulmuş Yoğurt", "kalori_kcal": 150},
    {"id": 952, "yemek_adi": "Dondurulmuş Meyve Püresi", "kalori_kcal": 80},
    {"id": 953, "yemek_adi": "Meyveli Meyve Suyu (Buzlu)", "kalori_kcal": 90},
    {"id": 954, "yemek_adi": "Suşi (Vegan)", "kalori_kcal": 35},
    {"id": 955, "yemek_adi": "Sebzeli Pilav", "kalori_kcal": 280},
    {"id": 956, "yemek_adi": "Mantarlı Pilav", "kalori_kcal": 310},
    {"id": 957, "yemek_adi": "Mercimekli Pilav", "kalori_kcal": 290},
    {"id": 958, "yemek_adi": "Nohutlu Pilav", "kalori_kcal": 320},
    {"id": 959, "yemek_adi": "Fasulyeli Pilav", "kalori_kcal": 310},
    {"id": 960, "yemek_adi": "Bezelyeli Pilav", "kalori_kcal": 280},
    {"id": 961, "yemek_adi": "Havuçlu Pilav", "kalori_kcal": 270},
    {"id": 962, "yemek_adi": "Domatesli Pilav", "kalori_kcal": 260},
    {"id": 963, "yemek_adi": "Sade Pilav", "kalori_kcal": 310},
    {"id": 964, "yemek_adi": "Tereyağlı Pilav", "kalori_kcal": 350},
    {"id": 965, "yemek_adi": "Zeytinyağlı Pilav", "kalori_kcal": 320},
    {"id": 966, "yemek_adi": "Et Suyu Pilav", "kalori_kcal": 340},
    {"id": 967, "yemek_adi": "Tavuk Suyu Pilav", "kalori_kcal": 330},
    {"id": 968, "yemek_adi": "Kemik Suyu Pilav", "kalori_kcal": 350},
    {"id": 969, "yemek_adi": "Şehriyeli Pilav", "kalori_kcal": 320},
    {"id": 970, "yemek_adi": "Arpa Şehriyeli Pilav", "kalori_kcal": 320},
    {"id": 971, "yemek_adi": "Tel Şehriyeli Pilav", "kalori_kcal": 320},
    {"id": 972, "yemek_adi": "Yıldız Şehriyeli Pilav", "kalori_kcal": 320},
    {"id": 973, "yemek_adi": "Mısırlı Pilav", "kalori_kcal": 310},
    {"id": 974, "yemek_adi": "Dereotlu Pilav", "kalori_kcal": 280},
    {"id": 975, "yemek_adi": "Maydanozlu Pilav", "kalori_kcal": 280},
    {"id": 976, "yemek_adi": "Naneli Pilav", "kalori_kcal": 280},
    {"id": 977, "yemek_adi": "Fesleğenli Pilav", "kalori_kcal": 280},
    {"id": 978, "yemek_adi": "Zerdeçallı Pilav", "kalori_kcal": 290},
    {"id": 979, "yemek_adi": "Safranlı Pilav", "kalori_kcal": 310},
    {"id": 980, "yemek_adi": "Köri Soslu Pilav", "kalori_kcal": 320},
    {"id": 981, "yemek_adi": "Kimyonlu Pilav", "kalori_kcal": 310},
    {"id": 982, "yemek_adi": "Karabiberli Pilav", "kalori_kcal": 310},
    {"id": 983, "yemek_adi": "Kekikli Pilav", "kalori_kcal": 310},
    {"id": 984, "yemek_adi": "Acı Biberli Pilav", "kalori_kcal": 310},
    {"id": 985, "yemek_adi": "Tatlı Biberli Pilav", "kalori_kcal": 310},
    {"id": 986, "yemek_adi": "Kuru Üzümlü Pilav", "kalori_kcal": 350},
    {"id": 987, "yemek_adi": "Kuş Üzümlü Pilav", "kalori_kcal": 340},
    {"id": 988, "yemek_adi": "Fıstıklı Pilav", "kalori_kcal": 380},
    {"id": 989, "yemek_adi": "Bademli Pilav", "kalori_kcal": 410},
    {"id": 990, "yemek_adi": "Cevizli Pilav", "kalori_kcal": 430},
    {"id": 991, "yemek_adi": "Fındıklı Pilav", "kalori_kcal": 420},
    {"id": 992, "yemek_adi": "Antep Fıstıklı Pilav", "kalori_kcal": 450},
    {"id": 993, "yemek_adi": "Kaju Fıstıklı Pilav", "kalori_kcal": 450},
    {"id": 994, "yemek_adi": "Yer Fıstıklı Pilav", "kalori_kcal": 450},
    {"id": 995, "yemek_adi": "Kestane Pilavı", "kalori_kcal": 420},
    {"id": 996, "yemek_adi": "Etli Büryan", "kalori_kcal": 650},
    {"id": 997, "yemek_adi": "Tavuklu Büryan", "kalori_kcal": 580},
    {"id": 998, "yemek_adi": "Sebzeli Büryan", "kalori_kcal": 450},
    {"id": 999, "yemek_adi": "Mantarlı Büryan", "kalori_kcal": 480},
    {"id": 1000, "yemek_adi": "Balıklı Büryan", "kalori_kcal": 520}
]


def enable_windows_dpi_awareness():
    """
    Windows'ta 125/150/200% ölçek (HiDPI) nedeniyle Tk arayüzü küçük kalabiliyor.
    En iyi pratik: Tk() oluşturulmadan önce DPI awareness çağrısı.
    """
    if sys.platform.startswith("win"):
        try:
            import ctypes
            # Windows 8.1+ Per-Monitor DPI
            ctypes.windll.shcore.SetProcessDpiAwareness(2)
        except Exception:
            try:
                import ctypes
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass


class KaloriUygulamasi:
    def __init__(self, master):
        self.master = master
        master.title("FitTrack Pro - Gramaj Destekli Takip")

        # Dinamik başlangıç (sabit geometry yerine)
        master.minsize(1100, 700)
        self._apply_tk_scaling()
        self._maximize_window()

        self.bg_main = "#1e272e"
        self.bg_card = "#2f3640"
        self.accent_blue = "#3498db"
        self.accent_green = "#2ecc71"
        self.accent_red = "#e74c3c"
        self.text_white = "#f5f6fa"

        master.configure(bg=self.bg_main)

        self.hedef_kalori = 2000
        self.ogunler_data = {}  # {ogun_adi: {'kaloriler': [], 'label_ref': widget}}

        # Plot resize debounce
        self._plot_resize_job = None

        self.setup_layout()
        self.setup_analysis_sidebar()
        self.master.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        """Uygulama kapanırken arkada process kalmasını engeller."""
        try:
            # 1) Planlanmış after işleri varsa iptal et
            if getattr(self, "_plot_resize_job", None) is not None:
                try:
                    self.master.after_cancel(self._plot_resize_job)
                except Exception:
                    pass
                self._plot_resize_job = None

            # 2) Matplotlib figürlerini kapat
            try:
                plt.close("all")
            except Exception:
                pass

            # 3) Açık Toplevel pencereler varsa kapat (varsa)
            try:
                for w in list(self.master.winfo_children()):
                    if isinstance(w, tk.Toplevel):
                        try:
                            w.destroy()
                        except Exception:
                            pass
            except Exception:
                pass

            # 4) Thread kullanıyorsanız (daemon olmayan) burada stop sinyali verin
            #    (Aşağıdaki gibi örnek bir stop_event yapınız varsa set edin)
            # if hasattr(self, "stop_event"):
            #     self.stop_event.set()

            # 5) Tk döngüsünü bitir
            try:
                self.master.quit()
            except Exception:
                pass
            try:
                self.master.destroy()
            except Exception:
                pass

            # 6) Normal çıkış
            sys.exit(0)

        except SystemExit:
            raise
        except Exception:
            # En son çare: her şeyi öldür (arka planda kalmayı kesin keser)
            os._exit(0)

    def _maximize_window(self):
        try:
            self.master.state("zoomed")  # Windows
            return
        except Exception:
            pass
        try:
            self.master.attributes("-zoomed", True)  # bazı Linux WM'ler
        except Exception:
            # Fallback
            self.master.geometry("1400x850")

    def _apply_tk_scaling(self):
        """
        Tk scaling: 1.0 ~ 96 DPI. HiDPI'da küçük görünmeyi düzeltir.
        """
        try:
            dpi = self.master.winfo_fpixels("1i")  # 1 inch kaç pixel
            scale = dpi / 96.0
            self.master.tk.call("tk", "scaling", scale)

            # Default fontu da okunabilirlik için biraz büyüt
            default_font = tkfont.nametofont("TkDefaultFont")
            base = default_font.cget("size")
            s = min(max(scale, 1.0), 1.6)
            default_font.configure(size=max(base, int(round(base * s))))
            self.master.option_add("*Font", default_font)
        except Exception:
            pass

    def setup_layout(self):
        self.left_container = tk.Frame(self.master, bg=self.bg_main)
        self.left_container.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=self.bg_main, borderwidth=0)
        style.configure("TNotebook.Tab", background=self.bg_card, foreground=self.text_white, padding=[20, 10])
        style.map("TNotebook.Tab", background=[("selected", self.accent_blue)])

        self.notebook = ttk.Notebook(self.left_container)
        self.notebook.pack(fill="both", expand=True)

        self.frame_profil = tk.Frame(self.notebook, bg=self.bg_main)
        self.frame_takip = tk.Frame(self.notebook, bg=self.bg_main)

        self.notebook.add(self.frame_profil, text="👤 HEDEF BELİRLEME")
        self.notebook.add(self.frame_takip, text="🍴 GÜNLÜK ÖĞÜNLER")

        self.setup_profil_content()
        self.setup_takip_content()

    def setup_profil_content(self):
        # Dinamik: kart artık pencereye göre büyür
        p_card = tk.Frame(self.frame_profil, bg=self.bg_card, padx=40, pady=30)
        p_card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.62, relheight=0.72)

        p_card.grid_columnconfigure(0, weight=0)
        p_card.grid_columnconfigure(1, weight=1)

        tk.Label(
            p_card,
            text="KİŞİSEL ANALİZ VE HEDEF",
            font=("Arial", 14, "bold"),
            bg=self.bg_card,
            fg=self.accent_blue,
        ).grid(row=0, columnspan=2, pady=(0, 20))

        self.cins_var = tk.StringVar(value="Erkek")
        tk.Label(p_card, text="Cinsiyet:", bg=self.bg_card, fg="white").grid(row=1, column=0, sticky="e", pady=5)
        c_frame = tk.Frame(p_card, bg=self.bg_card)
        c_frame.grid(row=1, column=1, sticky="w")
        tk.Radiobutton(
            c_frame, text="Erkek", variable=self.cins_var, value="Erkek",
            bg=self.bg_card, fg="white", selectcolor=self.bg_main
        ).pack(side="left")
        tk.Radiobutton(
            c_frame, text="Kadın", variable=self.cins_var, value="Kadın",
            bg=self.bg_card, fg="white", selectcolor=self.bg_main
        ).pack(side="left")

        fields = [("Yaş:", "yas"), ("Kilo (kg):", "kilo"), ("Boy (cm):", "boy")]
        self.p_inputs = {}
        for i, (txt, key) in enumerate(fields, 2):
            tk.Label(p_card, text=txt, bg=self.bg_card, fg="white").grid(row=i, column=0, sticky="e", pady=8)
            e = tk.Entry(p_card, bg=self.bg_main, fg="white", borderwidth=0, font=("Arial", 11))
            e.grid(row=i, column=1, padx=10, ipady=6, sticky="ew")
            self.p_inputs[key] = e

        tk.Label(p_card, text="Egzersiz Durumu:", bg=self.bg_card, fg="white").grid(row=5, column=0, sticky="e", pady=8)
        self.akt_combo = ttk.Combobox(
            p_card,
            values=["Hareketsiz", "Az Hareketli", "Orta Hareketli", "Çok Hareketli"],
            state="readonly",
            width=25,
        )
        self.akt_combo.set("Hareketsiz")
        self.akt_combo.grid(row=5, column=1, padx=10, sticky="ew")

        tk.Label(p_card, text="Kilo Hedefiniz:", bg=self.bg_card, fg="white").grid(row=6, column=0, sticky="e", pady=8)
        self.goal_combo = ttk.Combobox(
            p_card,
            values=["Kilo Vermek", "Stabil Kalmak", "Kilo Almak"],
            state="readonly",
            width=25,
        )
        self.goal_combo.set("Stabil Kalmak")
        self.goal_combo.grid(row=6, column=1, padx=10, sticky="ew")

        tk.Button(
            p_card,
            text="🎯 HESAPLA VE HEDEFİ GÜNCELLE",
            bg=self.accent_blue,
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            pady=12,
            padx=20,
            command=self.calculate_bmh_goal,
        ).grid(row=7, columnspan=2, pady=20, sticky="ew")

    def calculate_bmh_goal(self):
        try:
            k = float(self.p_inputs["kilo"].get().replace(",", "."))
            b = float(self.p_inputs["boy"].get().replace(",", "."))
            y = int(self.p_inputs["yas"].get())

            if self.cins_var.get() == "Erkek":
                bmh = (10 * k) + (6.25 * b) - (5 * y) + 5
            else:
                bmh = (10 * k) + (6.25 * b) - (5 * y) - 161

            akt_multiplier = {
                "Hareketsiz": 1.2,
                "Az Hareketli": 1.375,
                "Orta Hareketli": 1.55,
                "Çok Hareketli": 1.725,
            }
            tdee = bmh * akt_multiplier[self.akt_combo.get()]

            goal_adj = {"Kilo Vermek": -500, "Stabil Kalmak": 0, "Kilo Almak": 400}
            self.hedef_kalori = int(tdee + goal_adj[self.goal_combo.get()])

            messagebox.showinfo("Başarılı", f"Günlük Hedefiniz: {self.hedef_kalori} kcal")
            self.update_sidebar_ui()
        except Exception:
            messagebox.showerror("Hata", "Lütfen tüm bilgileri doğru girin.")

    def setup_takip_content(self):
        tk.Button(
            self.frame_takip,
            text="➕ YENİ ÖĞÜN GRUBU EKLE",
            bg=self.accent_green,
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            pady=15,
            command=self.add_ogun_group,
        ).pack(fill="x", pady=(0, 10))

        self.canvas = tk.Canvas(self.frame_takip, bg=self.bg_main, highlightthickness=0)
        self.scroll_frame = tk.Frame(self.canvas, bg=self.bg_main)
        self.sb = ttk.Scrollbar(self.frame_takip, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.sb.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.sb.pack(side="right", fill="y")
        self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        self.scroll_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

    def add_ogun_group(self):
        win = tk.Toplevel(self.master)
        win.configure(bg=self.bg_card)
        win.geometry("400x200")
        tk.Label(
            win,
            text="Öğün Adı (Örn: Kahvaltı):",
            bg=self.bg_card,
            fg="white",
            font=("Arial", 10),
        ).pack(pady=20)
        e = tk.Entry(win, font=("Arial", 12), width=30)
        e.pack()
        e.focus_set()
        tk.Button(
            win,
            text="OLUŞTUR",
            bg=self.accent_blue,
            fg="white",
            font=("Arial", 10, "bold"),
            command=lambda: [self.create_card(e.get()), win.destroy()],
        ).pack(pady=20)

    def create_card(self, name):
        if not name or name in self.ogunler_data:
            return
        self.ogunler_data[name] = {"kaloriler": []}

        card = tk.Frame(
            self.scroll_frame,
            bg=self.bg_card,
            padx=20,
            pady=20,
            highlightthickness=1,
            highlightbackground=self.accent_blue,
        )
        card.pack(fill="x", pady=10, padx=10)

        title_frame = tk.Frame(card, bg=self.bg_card)
        title_frame.pack(fill="x")

        tk.Label(
            title_frame,
            text=name.upper(),
            font=("Arial", 13, "bold"),
            bg=self.bg_card,
            fg=self.accent_blue,
        ).pack(side="left")
        self.ogunler_data[name]["label_ref"] = tk.Label(
            title_frame,
            text="(0 kcal)",
            font=("Arial", 11, "italic"),
            bg=self.bg_card,
            fg=self.text_white,
        )
        self.ogunler_data[name]["label_ref"].pack(side="left", padx=10)

        ctrl = tk.Frame(card, bg=self.bg_card)
        ctrl.pack(fill="x", pady=15)

        # Yemek Seçimi (Search + Combobox)
        all_food_values = [f"{y['yemek_adi']} ({y['kalori_kcal']} kcal)" for y in yemek_veritabani]

        tk.Label(ctrl, text="Ara:", bg=self.bg_card, fg="white").pack(side="left", padx=(0, 5))
        search_var = tk.StringVar()
        entry_search = tk.Entry(ctrl, textvariable=search_var, width=18, font=("Arial", 10))
        entry_search.pack(side="left", padx=(0, 8), ipady=3)

        cb = ttk.Combobox(
            ctrl,
            values=all_food_values,
            state="readonly",
            width=40,
            font=("Arial", 10),
        )
        cb.pack(side="left", padx=5, ipady=3)

        def _filter_foods(*_):
            q = (search_var.get() or "").strip().casefold()
            if not q:
                new_vals = all_food_values
            else:
                new_vals = [v for v in all_food_values if q in v.casefold()]

            cb["values"] = new_vals

            if cb.get() and cb.get() not in new_vals:
                cb.set("")

        search_var.trace_add("write", _filter_foods)

        entry_search.bind("<Down>", lambda e: (cb.focus_set(), cb.event_generate("<Down>")))

        # GRAMAJ / MİKTAR GİRİŞ
        tk.Label(ctrl, text="Miktar:", bg=self.bg_card, fg="white").pack(side="left", padx=2)
        entry_miktar = tk.Entry(ctrl, width=5, font=("Arial", 10), justify="center")
        entry_miktar.insert(0, "1")
        entry_miktar.pack(side="left", padx=5, ipady=3)
        tk.Label(ctrl, text="Pors./Adet", bg=self.bg_card, fg="#7f8c8d", font=("Arial", 8)).pack(side="left")

        list_area = tk.Frame(card, bg=self.bg_card)
        list_area.pack(fill="x")

        def add_f():
            selection = cb.get()
            miktar_str = entry_miktar.get()
            if not selection or not miktar_str:
                return

            try:
                miktar = float(miktar_str.replace(",", "."))
                fname = selection.split(" (")[0]
                f = next(y for y in yemek_veritabani if y["yemek_adi"] == fname)

                hesaplanan_kalori = int(f["kalori_kcal"] * miktar)
                self.ogunler_data[name]["kaloriler"].append(hesaplanan_kalori)

                row = tk.Frame(list_area, bg=self.bg_card)
                row.pack(fill="x", pady=3)

                tk.Label(
                    row,
                    text=f"• {f['yemek_adi']} (x{miktar})",
                    bg=self.bg_card,
                    fg="white",
                    font=("Arial", 10),
                ).pack(side="left")
                tk.Label(
                    row,
                    text=f"{hesaplanan_kalori} kcal",
                    bg=self.bg_card,
                    fg=self.accent_green,
                    font=("Arial", 10, "bold"),
                ).pack(side="left", padx=10)

                tk.Button(
                    row,
                    text="✕",
                    bg=self.accent_red,
                    fg="white",
                    relief="flat",
                    font=("Arial", 8, "bold"),
                    command=lambda r=row, n=name, val=hesaplanan_kalori: self.remove_food(r, n, val),
                ).pack(side="right")

                self.update_meal_total(name)
                self.update_sidebar_ui()
            except ValueError:
                messagebox.showerror("Hata", "Lütfen geçerli bir miktar girin (Örn: 1.5 veya 2)")

        tk.Button(
            ctrl,
            text="EKLE",
            bg=self.accent_blue,
            fg="white",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=20,
            command=add_f,
        ).pack(side="left", padx=10)

    def update_meal_total(self, ogun_name):
        total = sum(self.ogunler_data[ogun_name]["kaloriler"])
        self.ogunler_data[ogun_name]["label_ref"].config(text=f"({total} kcal)")

    def remove_food(self, row_widget, ogun_name, kalori):
        row_widget.destroy()
        self.ogunler_data[ogun_name]["kaloriler"].remove(kalori)
        self.update_meal_total(ogun_name)
        self.update_sidebar_ui()

    def setup_analysis_sidebar(self):
        # Sağ panel
        self.right_panel = tk.Frame(self.master, bg=self.bg_card, width=380)
        self.right_panel.pack(side="right", fill="both", padx=(0, 20), pady=20)
        self.right_panel.pack_propagate(False)

        # Sağ panelde grid ile responsive düzen (grafik büyüsün)
        self.right_panel.grid_columnconfigure(0, weight=1)
        self.right_panel.grid_rowconfigure(1, weight=1)

        tk.Label(
            self.right_panel,
            text="GÜNLÜK ANALİZ",
            font=("Arial", 18, "bold"),
            bg=self.bg_card,
            fg="white",
        ).grid(row=0, column=0, pady=(25, 10), sticky="n")

        self.plot_container = tk.Frame(self.right_panel, bg=self.bg_card)
        self.plot_container.grid(row=1, column=0, sticky="nsew", padx=15, pady=5)

        self.fig, self.ax = plt.subplots(figsize=(4, 5), facecolor=self.bg_card)
        self.canvas_plot = FigureCanvasTkAgg(self.fig, master=self.plot_container)
        self.canvas_plot.get_tk_widget().pack(fill="both", expand=True)

        self.lbl_stats = tk.Label(
            self.right_panel,
            text="",
            font=("Arial", 13),
            bg=self.bg_card,
            fg="white",
            justify="left",
        )
        self.lbl_stats.grid(row=2, column=0, pady=(10, 20), padx=15, sticky="s")

        # Plot alanı büyüdükçe fig de büyüsün
        self.plot_container.bind("<Configure>", self._schedule_plot_resize)

        self.update_sidebar_ui()

    def _schedule_plot_resize(self, event=None):
        # Debounce: configure event çok sık gelir
        if self._plot_resize_job is not None:
            try:
                self.master.after_cancel(self._plot_resize_job)
            except Exception:
                pass
        self._plot_resize_job = self.master.after(80, self._resize_plot_to_container)

    def _resize_plot_to_container(self):
        self._plot_resize_job = None
        try:
            w = self.plot_container.winfo_width()
            h = self.plot_container.winfo_height()
            if w < 50 or h < 50:
                return

            # pixel -> inch
            dpi = self.fig.get_dpi()
            self.fig.set_size_inches(w / dpi, h / dpi, forward=True)
            self.canvas_plot.draw_idle()
        except Exception:
            pass

    def update_sidebar_ui(self):
        total = sum([sum(v["kaloriler"]) for v in self.ogunler_data.values()])

        self.ax.clear()
        self.ax.set_facecolor(self.bg_card)

        color = self.accent_green if total <= self.hedef_kalori else self.accent_red
        self.ax.bar(["HEDEF", "ALINAN"], [self.hedef_kalori, total], color=[self.accent_blue, color])
        self.ax.tick_params(colors="white")

        # Matplotlib eksen yazılarını daha okunur yap
        for spine in self.ax.spines.values():
            spine.set_color("white")

        self.canvas_plot.draw_idle()

        kalan = self.hedef_kalori - total
        txt = f"🎯 Günlük Hedef: {self.hedef_kalori} kcal\n🍎 Toplam Alınan: {int(total)} kcal\n"
        txt += f"{'═' * 22}\n"
        txt += f"✅ Kalan: {int(kalan)} kcal" if kalan >= 0 else f"⚠️ Hedef Aşımı: {int(abs(kalan))} kcal"
        self.lbl_stats.config(text=txt)


if __name__ == "__main__":
    enable_windows_dpi_awareness()
    root = tk.Tk()
    app = KaloriUygulamasi(root)
    root.mainloop()
