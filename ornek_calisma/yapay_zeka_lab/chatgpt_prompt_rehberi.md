# 🤖 ChatGPT Prompt (İstem) Yazma Rehberi

Yapay zeka araçlarından en iyi verimi alabilmek için "Prompt Engineering" (İstem Mühendisliği) tekniklerini öğrenmek önemlidir.

## 1. Etkili Prompt Formülü
Mükemmel bir prompt genellikle şu bileşenleri içerir:

1. **Rol (Persona)**: Yapay zekaya kim gibi davranması gerektiğini söyleyin.
2. **Görev (Task)**: Ne yapmasını istediğinizi net bir şekilde belirtin.
3. **Bağlam (Context)**: Arkaplan bilgisi verin.
4. **Format (Output)**: Cevabı nasıl istediğinizi belirtin (Liste, Tablo, Kod, Metin vb.).

### Örnek Şablon:
> "Sen uzman bir **[ROL]** gibi davran. Benim için **[GÖREV]** yap. Hedef kitlem **[BAĞLAM]**. Sonucu **[FORMAT]** olarak ver."

## 2. Prompt Örnekleri

### ❌ Kötü Prompt:
> "Bana bir diyet listesi hazırla."
*(Çok genel, kişiye özel değil)*

### ✅ İyi Prompt:
> "Sen profesyonel bir diyetisyensin. 20 yaşında, üniversite öğrencisi ve spor yapan bir birey için, bütçe dostu ve hazırlaması kolay yemeklerden oluşan 1 haftalık sağlıklı beslenme planı hazırla. Sonucu tablo formatında ver ve her gün için kalori miktarını ekle."

## 3. İleri Seviye Teknikler

### A. Zincirleme Düşünce (Chain of Thought)
Yapay zekanın adım adım düşünmesini sağlayın.
> "...Cevabı vermeden önce, bu sonuca nasıl ulaştığını adım adım açıkla."

### B. Örnek Verme (Few-Shot Prompting)
Ona ne istediğinize dair örnekler gösterin.
> "Aşağıdaki kelimeleri şu formatta cümleye çevir:
> Elma -> Elma kırmızı ve tatlı bir meyvedir.
> Araba -> Araba ulaşım için kullanılan bir araçtır.
> Güneş -> [Yapay Zeka Burayı Tamamlasın]"

## 4. Uygulama Görevi
Aşağıdaki senaryolardan birini seçin ve ChatGPT üzerinde deneyin:

1. **Senaryo 1 (Eğitim)**: "Bana Kuantum Fiziğini 5 yaşındaki bir çocuğun anlayabileceği basitlikte anlat."
2. **Senaryo 2 (Yazılım)**: "Python ile basit bir hesap makinesi kodu yaz ve kodun her satırını yorum satırlarıyla açıkla."
3. **Senaryo 3 (Yaratıcılık)**: "Gelecekte geçen bir bilim kurgu hikayesi için 5 farklı kısa olay örgüsü (plot twist) önerisi sun."

**Sonuçları bir dokümana kaydedin ve hangi promptun daha iyi çalıştığını analiz edin.**
