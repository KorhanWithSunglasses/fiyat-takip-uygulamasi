import streamlit as st
import requests
from bs4 import BeautifulSoup

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="Fiyat Takip Robotu", layout="wide")

# Başlık
st.title("🛒 Fiyat Takip Robotu - MVP v1")

# --- KULLANICI GİRİŞİ ---
# Kullanıcıdan bir Migros linki isteyelim
url = st.text_input("Takip edilecek Migros ürün linkini yapıştır:", "")

# --- BUTON VE İŞLEM ---
if st.button("Fiyatı Getir"):
    if url:
        try:
            # 1. Tarayıcı gibi davranmak için kimlik (User-Agent) oluşturuyoruz
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
            }
            
            # 2. Siteye git ve veriyi çek
            response = requests.get(url, headers=headers)
            
            # 3. Gelen veriyi çorba gibi karıştırıp ayıklanabilir hale getir (BeautifulSoup)
            soup = BeautifulSoup(response.content, "html.parser")
            
            # 4. Ürün Adını Bul (Migros sitesindeki özel etiketlere göre)
            # Not: Migros sitesi değişirse burayı güncellememiz gerekebilir.
            product_name = soup.find("h1").get_text(strip=True)
            
            # 5. Fiyatı Bul
            # Migros'ta fiyatlar genellikle 'sales-price' sınıfında olur.
            # Alternatif sınıfları da deniyoruz garanti olsun diye.
            price_element = soup.find("div", class_="product-price") 
            if not price_element:
                price_element = soup.find("span", class_="amount")
            
            if price_element:
                price = price_element.get_text(strip=True)
            else:
                price = "Fiyat Bulunamadı"

            # --- SONUÇLARI GÖSTER ---
            st.success("Veri Başarıyla Çekildi!")
            st.metric(label="Ürün Adı", value=product_name)
            st.metric(label="Fiyat", value=price)
            
            # Resim varsa onu da gösterelim (Bonus)
            image_tag = soup.find("img", {"class": "product-image"})
            if image_tag:
                st.image(image_tag['src'], width=200)

        except Exception as e:
            st.error(f"Bir hata oluştu: {e}")
            st.info("Lütfen geçerli bir Migros ürün linki girdiğinden emin ol.")
    else:
        st.warning("Lütfen önce bir link yapıştır.")