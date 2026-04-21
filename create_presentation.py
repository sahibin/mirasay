#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
18 Mart Çanakkale Zaferi Sunumu
12 slayttan oluşan profesyonel bir PowerPoint sunumu oluşturur.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    # Sunumu oluştur
    prs = Presentation()
    
    # Slayt 1: Kapak Sayfası
    slide_layout = prs.slide_layouts[6]  # Boş slayt
    slide = prs.slides.add_slide(slide_layout)
    
    # Arka plan rengi (koyu kırmızı/bordo)
    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 
        Inches(0), Inches(0), 
        Inches(10), Inches(7.5)
    )
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(139, 0, 0)
    background.line.fill.background()
    
    # Başlık
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "18 MART ÇANAKKALE ZAFERİ"
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Alt başlık
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.text = "Bir Milletin Destanı"
    subtitle_para.font.size = Pt(28)
    subtitle_para.font.color.rgb = RGBColor(255, 215, 0)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Tarih
    date_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.5), Inches(9), Inches(1))
    date_frame = date_box.text_frame
    date_para = date_frame.paragraphs[0]
    date_para.text = "18 Mart 1915"
    date_para.font.size = Pt(24)
    date_para.font.color.rgb = RGBColor(255, 255, 255)
    date_para.alignment = PP_ALIGN.CENTER
    
    # Slayt 2: Giriş ve Önem
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Başlık
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Çanakkale Zaferi'nin Önemi"
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    # İçerik
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• I. Dünya Savaşı'nın seyrini değiştiren en önemli cephelerden biri",
        "• Türk milletinin bağımsızlık mücadelesinin simgesi",
        "• Mustafa Kemal Atatürk'ün askeri dehasının ilk büyük kanıtı",
        "• Bir imparatorluğun son büyük zaferi ve Cumhuriyet'in habercisi",
        "• Dünya tarihindeki en büyük deniz savaşlarından biri",
        "• Türk askerinin cesaret ve fedakarlığının dünya çapında tanınması"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(20)
        para.space_after = Pt(14)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 3: Tarihsel Arka Plan
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Tarihsel Arka Plan"
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• I. Dünya Savaşı (1914-1918): Osmanlı İmparatorluğu İttifak Devletleri yanında",
        "• İtilaf Devletleri'nin hedefi: İstanbul'u alarak Osmanlı'yı savaş dışı bırakmak",
        "• Rusya'ya yardım götürmek ve Karadeniz yolunu açmak",
        "• Savaşın süresini kısaltma stratejisi",
        "• Çanakkale Boğazı'nın stratejik önemi: Asya-Avrupa bağlantısı",
        "• Dönemin Osmanlı durumu: 'Hasta Adam' olarak nitelendirilen imparatorluk"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(12)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 4: İtilaf Devletleri'nin Planı
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "İtilaf Devletleri'nin Saldırı Planı"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• Donanma ile doğrudan boğazı geçme planı",
        "• Katılan ülkeler: İngiltere, Fransa, Avustralya, Yeni Zelanda, Hindistan",
        "• Gemiler: 18 zırhlı savaş gemisi, çok sayıda yardımcı gemi",
        "• Toplam güç: 800'den fazla top, yüzbinlerce asker",
        "• Plan aşamaları:",
        "  - Boğaz girişindeki tahkimatları susturmak",
        "  - Mayınları temizlemek",
        "  - İstanbul'a ulaşarak Osmanlı hükümetini teslim almak"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 5: Osmanlı Savunma Hazırlıkları
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Osmanlı Savunma Hazırlıkları"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• Boğaz tahkimatları güçlendirildi",
        "• 300'den fazla top mevzilendirildi",
        "• 400'den fazla mayın döşendi",
        "• Nusret Mayın Gemisi'nin kritik rolü (8 Mart 1915)",
        "• Alman General Liman von Sanders'in danışmanlığı",
        "• 5. Ordu'nun kurulması ve bölgeye sevki",
        "• Yerli ve yabancı subayların işbirliği"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 6: 18 Mart Deniz Savaşları
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "18 Mart 1915: Büyük Taarruz"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• Sabah 08:15'te başlayan büyük taarruz",
        "• İlk hedef: Boğaz girişindeki tahkimatlar",
        "• Öğleden sonra: Mayın hatlarına yaklaşma",
        "• Bouvet zırhlısının batışı (18:05)",
        "• HMS Irresistible ve HMS Ocean'in batışı",
        "• Fransız gemileri Suffren ve Gaulois'in ağır hasarı",
        "• Akşam saatlerinde İtilaf donanmasının çekilmesi",
        "• Sonuç: Tam Türk zaferi!"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 7: Mustafa Kemal'in Rolü
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Mustafa Kemal'in Destansı Rolü"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• 19. Tümen Komutanı olarak Conkbayırı'nda",
        "• Emir beklemeden inisiyatif alma",
        "• Ünlü emri: 'Ben size taarruz etmiyorum, ölmeye emrediyorum!'",
        "• Askerlerinin moralini yükselten liderlik",
        "• Stratejik kararlarıyla düşmanı durdurma",
        "• 'Çanakkale Geçilmez!' ruhunun yaratıcısı",
        "• Geleceğin Atatürk'ünün ilk büyük başarısı"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 8: Kara Savaşları
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Kara Savaşları (25 Nisan 1915 - 9 Ocak 1916)"
    title_para.font.size = Pt(28)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• Gelibolu Yarımadası'na çıkarma harekatı",
        "• ANZAK Koyu'nda şiddetli çatışmalar",
        "• Arıburnu, Conkbayırı, Anafartalar muharebeleri",
        "• Seddülbahir cephesinde kanlı savaşlar",
        "• Siper savaşları ve yakın dövüşler",
        "• Her iki taraf da ağır kayıplar verdi",
        "• 8 ay süren mücadele sonunda İtilaf kuvvetlerinin tahliyesi",
        "• Türk askerinin savunma kahramanlığı"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(17)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 9: Kayıplar ve İnsan Bedeli
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "İnsan Bedeli: Kayıplar"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "OSMANLI DEVLETİ:",
        "  • Şehit: ~57.000",
        "  • Yaralı: ~100.000",
        "  • Kayıp/Esir: ~20.000",
        "",
        "İTİLAF DEVLETLERİ:",
        "  • Ölü: ~71.000 (İngiliz, Fransız, ANZAK)",
        "  • Yaralı: ~170.000",
        "  • Kayıp/Esir: ~10.000",
        "",
        "• Toplamda 400.000'den fazla insan etkilenmiştir",
        "• Her şehit bir aile, bir gelecek anlamına geliyordu"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(8)
        if "OSMANLI" in point or "İTİLAF" in point:
            para.font.bold = True
            para.font.color.rgb = RGBColor(139, 0, 0)
        else:
            para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 10: Çanakkale'nin Dünya Tarihindeki Yeri
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Dünya Tarihindeki Önemi"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• I. Dünya Savaşı'nın en uzun süren cephesi",
        "• Savaşın 2 yıl uzamasına neden oldu",
        "• Rus Çarlığı'nın çöküşüne dolaylı katkı",
        "• ANZAK efsanesinin doğuşu (Avustralya ve NZ kimliği)",
        "• Winston Churchill'in siyasi kariyerinde dönüm noktası",
        "• Modern Türkiye'nin kuruluş sürecine etkisi",
        "• Askeri tarihte savunma savaşlarının en başarılı örneği",
        "• Uluslararası saygı ve barış sembolü haline gelmesi"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(17)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 11: Çanakkale Ruhu ve Mirası
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Çanakkale Ruhu ve Mirası"
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(139, 0, 0)
    
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    points = [
        "• Vatan sevgisi ve fedakarlık örneği",
        "• 'Çanakkale Geçilmez!' millî sloganı",
        "• Mehmetçik destanı ve kahramanlık örnekleri",
        "• Seyit Onbaşı, Koca Seyit, Hasan Mevsuf gibi isimler",
        "• Düşmana saygı ve insaniyet dersi",
        "• Atatürk'ün ANZAK'lara mektubu: Barış mesajı",
        "• Her yıl 18 Mart'ta anılması geleneği",
        "• Genç nesillere aktarılması gereken değerler"
    ]
    
    for i, point in enumerate(points):
        if i == 0:
            para = content_frame.paragraphs[0]
        else:
            para = content_frame.add_paragraph()
        para.text = point
        para.font.size = Pt(18)
        para.space_after = Pt(10)
        para.font.color.rgb = RGBColor(50, 50, 50)
    
    # Slayt 12: Sonuç ve Dua
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Arka plan
    background = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 
        Inches(0), Inches(0), 
        Inches(10), Inches(7.5)
    )
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(139, 0, 0)
    background.line.fill.background()
    
    # Başlık
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_para = title_frame.paragraphs[0]
    title_para.text = "Şehitlerimize Minnetle..."
    title_para.font.size = Pt(36)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Atatürk'ün sözü
    quote_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(3))
    quote_frame = quote_box.text_frame
    quote_frame.word_wrap = True
    
    quote = """\"Bu memleketin çocuklarını gömüp de 
başını eğmeyen analara,
Vatan uğruna can veren şehitlere,
Gazi olanlara...
Sonsuz minnet ve şükranlarımız vardır.\""""
    
    quote_para = quote_frame.paragraphs[0]
    quote_para.text = quote
    quote_para.font.size = Pt(22)
    quote_para.font.color.rgb = RGBColor(255, 215, 0)
    quote_para.alignment = PP_ALIGN.CENTER
    quote_para.space_after = Pt(20)
    
    # Alt metin
    footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(5), Inches(9), Inches(1.5))
    footer_frame = footer_box.text_frame
    footer_para = footer_frame.paragraphs[0]
    footer_para.text = "18 Mart Çanakkale Zaferi ve Şehitleri Anma Günü\nHer yıl saygı ve minnetle anıyoruz."
    footer_para.font.size = Pt(20)
    footer_para.font.color.rgb = RGBColor(255, 255, 255)
    footer_para.alignment = PP_ALIGN.CENTER
    
    # Kaydet
    output_file = "/workspace/Canakkale_Zaferi_Sunumu.pptx"
    prs.save(output_file)
    
    return output_file

if __name__ == "__main__":
    print("Çanakkale Zaferi sunumu oluşturuluyor...")
    output = create_presentation()
    print(f"Sunum başarıyla oluşturuldu: {output}")
    print("Toplam slayt sayısı: 12")
