"""
Generator Dek Slide Presentasi Tugas Akhir PACD (Template Resmi UGM WIDE-v2)
- Menggunakan UGM WIDE-v2/Slide1.JPG (Cover) & Slide2.JPG (Slide 2 s.d. 13) sebagai native OOXML slide background
  (terkunci rapi, tidak tergeser saat diedit, dan tanpa mengubah elemen resmi template UGM).
- Menyisakan ruang kosong bersih di kanan bawah (x = 10,15 s.d. 13,33 in, y = 4,85 s.d. 6,90 in) di SEMUA 13 slide
  untuk menempelkan rekaman wajah (webcam overlay) saat rekaman presentasi.
- Output: video/Presentasi_PACD_Juyus_UGM.pptx (13 slide, 16:9 widescreen, Speaker Notes tertanam).
"""
from io import BytesIO
from pathlib import Path
from PIL import Image
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
HASIL = ROOT / "hasil"
UGM_DIR = ROOT / "UGM WIDE-v2"
BG_COVER = UGM_DIR / "Slide1.JPG"
BG_CONTENT = UGM_DIR / "Slide2.JPG"
OUT_PPTX = Path(__file__).resolve().parent / "Presentasi_PACD_Juyus_UGM.pptx"

# Palet Warna Resmi UGM WIDE-v2 + Aksen Ilmiah Harmonis
UGM_BLUE      = RGBColor(1, 74, 115)     # #014A73 (disampel langsung dari template)
UGM_BLUE_MID  = RGBColor(12, 102, 148)   # #0C6694
UGM_BLUE_SOFT = RGBColor(235, 244, 249)  # #EBF4F9
UGM_GOLD      = RGBColor(253, 212, 0)    # #FDD400 (disampel langsung dari template)
UGM_GOLD_DARK = RGBColor(161, 98, 7)     # #A16207 (kontras tajam untuk teks di latar terang)
UGM_GOLD_SOFT = RGBColor(255, 251, 235)  # #FFFBEB

WHITE         = RGBColor(255, 255, 255)
SURFACE_ALT   = RGBColor(248, 250, 252)  # #F8FAFC
ORANGE        = RGBColor(217, 79, 14)    # #D94F0E (aksen penemuan / Eureka)
ORANGE_SOFT   = RGBColor(255, 245, 238)  # #FFF5EE
GREEN         = RGBColor(21, 128, 61)    # #15803D (aksen M4 sukses)
GREEN_SOFT    = RGBColor(220, 252, 231)  # #DCFCE7
RED           = RGBColor(185, 28, 28)    # #B91C1C (aksen kasus gagal)
RED_SOFT      = RGBColor(254, 242, 242)  # #FEF2F2
PURPLE        = RGBColor(91, 33, 182)    # #5B21B6
PURPLE_SOFT   = RGBColor(245, 243, 255)  # #F5F3FF

TEXT_DARK     = RGBColor(15, 23, 42)     # #0F172A
TEXT_BODY     = RGBColor(51, 65, 85)     # #334155
TEXT_MUTED    = RGBColor(100, 116, 139)  # #64748B
BORDER        = RGBColor(203, 213, 225)  # #CBD5E1

FONT_MAIN = "Segoe UI"
W_IN, H_IN = 13.333, 7.5
TOTAL_SLIDES = 13


def set_native_bg_image(slide, img_path: Path):
    """Menyematkan JPG template sebagai native OOXML slide background (stretch-to-fill, terkunci)."""
    image_part, rId = slide.part.get_or_add_image_part(str(img_path))
    cSld = slide._element.cSld
    old_bg = cSld.find(qn("p:bg"))
    if old_bg is not None:
        cSld.remove(old_bg)
    bg_xml = f"""
    <p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
          xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
          xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
      <p:bgPr>
        <a:blipFill dpi="0" rotWithShape="1">
          <a:blip r:embed="{rId}"/>
          <a:srcRect/>
          <a:stretch><a:fillRect/></a:stretch>
        </a:blipFill>
        <a:effectLst/>
      </p:bgPr>
    </p:bg>
    """
    bg_el = etree.fromstring(bg_xml)
    cSld.insert(0, bg_el)


def add_rect(slide, left, top, width, height, fill_color, border_color=None, border_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    if rounded:
        try:
            shp.adjustments[0] = 0.08
        except Exception:
            pass
    return shp


def add_textbox(slide, left, top, width, height, text="", font_size=14, bold=False, italic=False,
                color=TEXT_BODY, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.16):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = FONT_MAIN
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def add_bullets(slide, left, top, width, height, items, font_size=12.5, color=TEXT_BODY,
                space_after=4, bullet_char="• "):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.14
        if isinstance(item, tuple):
            lead, rest = item
            r0 = p.add_run()
            r0.text = bullet_char + lead
            r0.font.name = FONT_MAIN
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = TEXT_DARK
            r1 = p.add_run()
            r1.text = rest
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = bullet_char + item
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            r.font.color.rgb = color
    return tb


def add_pill(slide, left, top, width, height, text, bg_color, text_color, font_size=10.0, border_color=None):
    shp = add_rect(slide, left, top, width, height, bg_color, border_color=border_color, border_pt=0.8, rounded=True)
    try:
        shp.adjustments[0] = 0.45
    except Exception:
        pass
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.0)
    tf.margin_bottom = Inches(0.0)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_MAIN
    r.font.size = Pt(font_size)
    r.font.bold = True
    r.font.color.rgb = text_color
    return shp


def add_image_fit(slide, img_source, left, top, max_w, max_h, border_color=BORDER):
    """Menyisipkan gambar dengan rasio aspek presisi & terpusat di dalam bounding box."""
    if isinstance(img_source, (str, Path)):
        with Image.open(img_source) as im:
            iw, ih = im.size
        src = str(img_source)
    else:
        img_source.seek(0)
        with Image.open(img_source) as im:
            iw, ih = im.size
        img_source.seek(0)
        src = img_source

    ratio = iw / ih
    if max_w / max_h > ratio:
        h = max_h
        w = h * ratio
    else:
        w = max_w
        h = w / ratio
    x = left + (max_w - w) / 2
    y = top + (max_h - h) / 2
    if border_color:
        add_rect(slide, x - 0.03, y - 0.03, w + 0.06, h + 0.06, WHITE, border_color=border_color, border_pt=0.9)
    return slide.shapes.add_picture(src, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_ugm_header(slide, slide_num, seg_badge, title, subtitle, accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT):
    """Header khusus template Slide2.JPG: sisi kiri bebas logo UGM kanan atas (x=9,13 s.d. 12,53, y=0,30 s.d. 0,90)."""
    set_native_bg_image(slide, BG_CONTENT)
    badge_w = min(6.2, max(2.8, len(seg_badge) * 0.090 + 0.40))
    add_pill(slide, 0.55, 0.24, badge_w, 0.27, seg_badge, badge_bg, accent, font_size=9.5)
    add_textbox(slide, 0.55, 0.54, 8.40, 0.48, title, font_size=21.5, bold=True, color=UGM_BLUE)
    if subtitle:
        add_textbox(slide, 0.55, 1.00, 10.70, 0.32, subtitle, font_size=11.8, color=TEXT_MUTED)
    add_pill(slide, 11.45, 0.98, 1.33, 0.27, f"Slide {slide_num} / {TOTAL_SLIDES}", UGM_BLUE_SOFT, UGM_BLUE, font_size=9.5)
    add_rect(slide, 0.55, 1.36, 1.45, 0.035, UGM_GOLD)
    add_rect(slide, 2.00, 1.37, 10.78, 0.015, BORDER)


def set_notes(slide, text):
    notes = slide.notes_slide
    notes.notes_text_frame.text = text.strip()


def make_cropped_teaser():
    """Potong kolom kanan dari 06_diagnosis_penolakan.png (IMG_5083: M3 0/12 vs M4 11/12)."""
    with Image.open(HASIL / "06_diagnosis_penolakan.png") as im:
        w, h = im.size
        crop = im.crop((int(w * 0.66), 0, w, h))
        buf = BytesIO()
        crop.save(buf, format="PNG")
        buf.seek(0)
        return buf


def build_deck():
    prs = Presentation()
    prs.slide_width = Inches(W_IN)
    prs.slide_height = Inches(H_IN)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: COVER (UGM WIDE-v2/Slide1.JPG) | Webcam kanan bawah bersih
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_native_bg_image(s1, BG_COVER)

    add_pill(s1, 4.15, 0.46, 4.75, 0.32, "TUGAS AKHIR PACD  •  STUDI KASUS A (KOIN)", UGM_GOLD_SOFT, UGM_GOLD_DARK,
             font_size=10.2, border_color=UGM_GOLD)

    add_textbox(s1, 4.15, 0.88, 5.55, 1.10,
                "Menghitung Koin Itu Mudah…\nSampai Terkena Bayangan!",
                font_size=24.5, bold=True, color=UGM_BLUE, line_spacing=1.12)

    add_textbox(s1, 4.15, 2.08, 5.50, 1.15,
                "Penghitungan dan Analisis Ukuran Koin pada Citra Digital:\n"
                "Perbandingan Otsu Global Thresholding, Local Adaptive Thresholding,\n"
                "Shape Filtering, hingga Dual-Polarity pada 145 Foto Dunia Nyata",
                font_size=11.5, color=TEXT_BODY, line_spacing=1.26)

    for idx, (val, lbl, col, bg) in enumerate([
        ("145 Citra", "1.731 koin (CC BY 4.0)", UGM_BLUE, UGM_BLUE_SOFT),
        ("F1 → 0,814", "Naik dari 0,533 (Hold-out)", GREEN, GREEN_SOFT),
        ("r = 0,941", "Relative error 3,88%", ORANGE, ORANGE_SOFT),
    ]):
        lx = 4.15 + idx * 1.84
        add_rect(s1, lx, 3.42, 1.74, 0.88, bg, border_color=BORDER, rounded=True)
        add_textbox(s1, lx + 0.08, 3.48, 1.58, 0.38, val, font_size=16.5, bold=True, color=col, align=PP_ALIGN.CENTER)
        add_textbox(s1, lx + 0.08, 3.88, 1.58, 0.36, lbl, font_size=8.8, color=TEXT_BODY, align=PP_ALIGN.CENTER)

    add_rect(s1, 9.78, 0.46, 3.07, 4.20, WHITE, border_color=BORDER, rounded=True)
    add_pill(s1, 9.92, 0.58, 2.79, 0.27, "TEMUAN: 0/12 → 11/12 KOIN", GREEN_SOFT, GREEN, font_size=9.0)
    add_image_fit(s1, make_cropped_teaser(), 9.90, 0.90, 2.83, 3.30, border_color=None)
    add_textbox(s1, 9.90, 4.22, 2.83, 0.38,
                "Atas: M3 terkecoh bayangan (0/12). Bawah: M4 pulih (11/12).",
                font_size=8.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.12)

    add_rect(s1, 4.15, 4.54, 5.80, 2.18, WHITE, border_color=BORDER, rounded=True)
    add_rect(s1, 4.15, 4.54, 0.11, 2.18, UGM_BLUE)
    add_rect(s1, 4.26, 4.54, 0.05, 2.18, UGM_GOLD)
    add_textbox(s1, 4.46, 4.66, 5.35, 0.34, "Juyus Muhammad Adinulhaq", font_size=17.5, bold=True, color=TEXT_DARK)
    add_textbox(s1, 4.46, 5.02, 5.35, 0.28, "NIM: 25/572923/PPA/07202  •  Magister Ilmu Komputer, FMIPA UGM",
                font_size=11.5, bold=True, color=UGM_BLUE)
    add_textbox(s1, 4.46, 5.38, 5.35, 0.62,
                "Mata Kuliah: Analisis dan Pengolahan Citra Digital (Semester 2 / 2026)\n"
                "Dosen Pengampu: Dr. Raden Sumiharto, S.Si., M.Kom.",
                font_size=11.0, color=TEXT_BODY, line_spacing=1.24)
    add_textbox(s1, 4.46, 6.18, 5.35, 0.34,
                "Repository: github.com/haqiqien/coin-segmentation-dual-polarity",
                font_size=10.2, italic=True, color=TEXT_MUTED)

    set_notes(s1, """[00:00 s.d. 00:45 | Pembukaan & Identitas | Intonasi: sopan, cerah, tersenyum, tempo hangat]
Assalamu'alaikum warahmatullahi wabarakatuh. Sebelumnya terima kasih atas waktu dan kesempatannya, Pak Raden. Perkenalkan, saya Juyus Muhammad Adinulhaq, NIM 25/572923/PPA/07202, dari Magister Ilmu Komputer FMIPA UGM. Pada kesempatan kali ini, saya izin mempresentasikan proyek akhir mengenai penghitungan dan analisis ukuran koin pada citra digital.
Dalam pembelajaran pengolahan citra digital, penghitungan koin sering dijadikan contoh klasik yang terlihat sederhana. Cukup menggunakan Otsu global thresholding, objek koin langsung terpisah dari latar.
Namun, apakah sesederhana itu ketika koin difoto langsung menggunakan kamera HP di atas karpet merah, meja kayu, dan terkena bayangan tangan?
Ternyata hasilnya penuh kejutan. Pada perbandingan di sebelah kanan, metode yang sebelumnya akurat justru mendeteksi nol koin. Melalui satu perbaikan sederhana, yaitu pendekatan dual-polarity, hasil deteksinya langsung meningkat menjadi 11 dari 12 koin. Mari kita bahas proses analisisnya dari awal.""")

    # =========================================================================
    # SLIDE 2: PERMASALAHAN & TUJUAN (00:45 s.d. 02:00)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_ugm_header(s2, 2, "SEGMEN 2  •  PERMASALAHAN & TUJUAN",
                   "Kondisi Ideal vs Foto HP Dunia Nyata: Kenapa Gagal?",
                   "Asumsi histogram bimodal di laboratorium langsung runtuh saat koin difoto dengan kamera HP biasa.",
                   accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT)

    add_rect(s2, 0.55, 1.52, 5.95, 3.12, UGM_BLUE_SOFT, border_color=BORDER, rounded=True)
    add_pill(s2, 0.75, 1.68, 3.10, 0.28, "KONDISI LABORATORIUM IDEAL", WHITE, UGM_BLUE, font_size=9.8)
    add_bullets(s2, 0.75, 2.08, 5.55, 2.40, [
        ("Latar polos & rata: ", "kontras antara koin dan latar belakang sangat bersih."),
        ("Histogram bimodal: ", "Otsu global thresholding langsung memisahkan semua objek."),
        ("Cahaya seragam: ", "bebas bayangan tangan, bebas specular reflection logam tajam."),
    ], font_size=12.8, space_after=8)

    add_rect(s2, 6.80, 1.52, 5.98, 3.12, ORANGE_SOFT, border_color=ORANGE, border_pt=1.3, rounded=True)
    add_pill(s2, 7.00, 1.68, 3.45, 0.28, "DI DUNIA NYATA (FOTO HP HANDHELD)", WHITE, ORANGE, font_size=9.8)
    add_bullets(s2, 7.00, 2.06, 5.58, 2.46, [
        ("Latar kompleks & bertekstur: ", "karpet merah berbintik, serat kayu, hingga kain motif kucing hitam putih."),
        ("Bayangan tangan & HP: ", "jatuh tepat di atas koin sehingga intensitas koin anjlok mendekati latar."),
        ("Kilap logam & dwilogam: ", "koin 10 Baht (cincin perak + tengah kuningan) mudah terbelah."),
        ("Dilema klasik: ", "global thresholding kehilangan koin; local thresholding mengira karpet sebagai koin!"),
    ], font_size=12.2, space_after=5)

    add_rect(s2, 0.55, 4.85, 9.40, 1.91, WHITE, border_color=UGM_BLUE, border_pt=1.2, rounded=True)
    add_rect(s2, 0.55, 4.85, 9.40, 0.40, UGM_BLUE)
    add_textbox(s2, 0.74, 4.91, 9.0, 0.28, "Target Pipeline Klasik (scikit-image) & 3 Pertanyaan Utama Proyek Ini",
                font_size=12.5, bold=True, color=WHITE)

    qs = [
        ("1", "Metode Paling Tahan?", "Dari M1 s.d. M4, mana terbaik di hold-out untuk counting (MAE, F1) & akurasi ukuran?"),
        ("2", "Tahan Variasi Cahaya?", "Bagaimana tingkat kecerahan & gradien cahaya memengaruhi tiap metode?"),
        ("3", "Kenapa Gagal & Solusinya?", "Di tahap apa M3 gagal, sejauh mana M4 menolong, & apa PR tersisa?"),
    ]
    for i, (num, qt, qd) in enumerate(qs):
        qx = 0.72 + i * 3.08
        add_pill(s2, qx, 5.36, 0.34, 0.34, num, UGM_GOLD, UGM_BLUE, font_size=11.5)
        add_textbox(s2, qx + 0.42, 5.35, 2.52, 0.30, qt, font_size=11.5, bold=True, color=UGM_BLUE)
        add_textbox(s2, qx, 5.74, 2.92, 0.94, qd, font_size=10.3, color=TEXT_BODY, line_spacing=1.15)

    set_notes(s2, """[00:45 s.d. 02:00 | Permasalahan & Tujuan | Intonasi: mengalir santai, lebih hidup saat masuk sisi kanan]
Seperti di sisi kiri, pada kondisi laboratorium ideal, latarnya polos dan histogramnya bimodal, jadi Otsu global thresholding saja langsung beres.
Tapi begitu masuk ke foto HP dunia nyata di sebelah kanan, tantangannya jauh lebih kompleks. Latarnya tidak polos, mulai dari karpet merah berbintik, meja kayu berserat, sampai kain bermotif kucing hitam putih. Belum lagi bayangan tangan yang jatuh tepat di atas koin, serta koin 10 Baht yang bersifat dwilogam (cincin luarnya perak, tengahnya kuningan) sehingga mudah terpecah saat disegmentasi. Akhirnya muncul dilema: global thresholding membuat sebagian koin hilang, sedangkan local thresholding justru mengira tekstur karpet sebagai puluhan koin palsu.
Karena itu, saya merancang pipeline pengolahan citra klasik berbasis scikit-image untuk menjawab tiga pertanyaan di bawah: metode mana yang paling tahan di uji hold-out untuk menghitung dan mengukur koin, bagaimana ketahanannya terhadap variasi pencahayaan, serta mengapa koin bisa terlewat dan bagaimana cara memperbaikinya?""")

    # =========================================================================
    # SLIDE 3: DATASET & AKUISISI CITRA (02:00 s.d. 03:00)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_ugm_header(s3, 3, "SEGMEN 3  •  DATASET & AKUISISI CITRA",
                   "Karakteristik Dataset: 145 Foto, 1.731 Koin Dunia Nyata",
                   "Coins Counting v1 oleh TryAnnotation (Roboflow Universe, CC BY 4.0, diakses 27 Nov 2026) tanpa augmentasi.",
                   accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT)

    add_image_fit(s3, HASIL / "02_contoh_dan_histogram.png", 0.55, 1.48, 12.23, 2.94)
    add_textbox(s3, 0.55, 4.46, 12.23, 0.26,
                "Enam contoh foto nyata dengan ground truth (atas) dan histogram grayscale (bawah): hampir tidak ada yang bimodal.",
                font_size=10.2, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    cards3 = [
        ("STATISTIK & SPLIT", UGM_BLUE, UGM_BLUE_SOFT,
         "• 145 foto 12 MP (4032×3024)\n• Train 102 (1.224 koin): kalibrasi & tuning\n• Hold-out 43 (valid+test): evaluasi murni"),
        ("5 LATAR & 6 DENOMINASI", ORANGE, ORANGE_SOFT,
         "• 6 kelas Baht Thailand (0,25 s.d. 10 Baht)\n• Karpet, kayu, motif kucing hitam putih, glossy, kain terang\n• Koin jarang bersentuhan (35 pasang)"),
        ("TEMUAN AUDIT DATA", GREEN, GREEN_SOFT,
         "• 144 dari 145 foto berisi tepat 12 koin\n• valid/IMG_5075: visual 12 koin, GT hanya 3 (label noise)\n• Tanpa acuan skala fisik (satuan piksel)"),
    ]
    for idx, (hd, col, bg, body) in enumerate(cards3):
        lx = 0.55 + idx * 3.18
        add_rect(s3, lx, 4.85, 3.04, 1.91, bg, border_color=BORDER, rounded=True)
        add_textbox(s3, lx + 0.12, 4.94, 2.80, 0.26, hd, font_size=10.5, bold=True, color=col)
        add_textbox(s3, lx + 0.12, 5.24, 2.80, 1.44, body, font_size=10.0, color=TEXT_BODY, line_spacing=1.22)

    set_notes(s3, """[02:00 s.d. 03:00 | Dataset & Akuisisi | Intonasi: antusias dan jelas saat memaparkan temuan data]
Dataset yang digunakan adalah Coins Counting v1 oleh TryAnnotation di Roboflow Universe berlisensi CC BY 4.0, diakses pada 27 November 2026, berisi 145 foto 12 megapiksel dengan total 1.731 koin tanpa augmentasi.
Dari hasil eksplorasi data, ada tiga temuan penting. Pertama, koin terdiri atas enam denominasi Baht Thailand pada lima jenis latar berbeda, termasuk kain bermotif kucing hitam putih seperti pada kolom keempat di bagian atas. Histogram grayscale di bawahnya hampir tidak pernah berbentuk bimodal.
Kedua, koin jarang saling bersentuhan, hanya 35 pasang, sehingga tantangan utamanya berasal dari tekstur latar dan bayangan.
Ketiga, ditemukan satu kasus label noise pada valid/IMG_5075: secara visual terlihat 12 koin, namun ground truth hanya mencatat 3 koin. Agar evaluasi bebas data leakage, 102 citra train dipakai khusus untuk kalibrasi dan tuning, sedangkan 43 citra valid dan test dikunci sebagai hold-out murni.""")

    # =========================================================================
    # SLIDE 4: METODOLOGI & PIPELINE (03:00 s.d. 03:45)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_ugm_header(s4, 4, "SEGMEN 4A  •  METODOLOGI & PIPELINE",
                   "Pipeline 6 Komponen dan Pencegahan Data Leakage",
                   "Enam tahap utama pengolahan citra ditambah siklus umpan balik diagnosis M3 ke M4 Dual-Polarity.",
                   accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT)

    add_image_fit(s4, HASIL / "00_diagram_pipeline.png", 0.55, 1.48, 8.40, 4.24)

    add_rect(s4, 9.15, 1.48, 3.63, 1.54, WHITE, border_color=BORDER, rounded=True)
    add_rect(s4, 9.15, 1.48, 3.63, 0.34, UGM_BLUE)
    add_textbox(s4, 9.28, 1.52, 3.38, 0.26, "Preprocessing & Morfologi", font_size=11.0, bold=True, color=WHITE)
    add_bullets(s4, 9.26, 1.88, 3.40, 1.10, [
        ("Resize 800 px ", "(PIL LANCZOS, cepat & konsisten)."),
        ("Grayscale + Gaussian blur ", "(σ=1,5), morphological opening, fill holes."),
    ], font_size=9.8, space_after=3)

    add_rect(s4, 9.15, 3.14, 3.63, 1.56, GREEN_SOFT, border_color=GREEN, rounded=True)
    add_textbox(s4, 9.28, 3.22, 3.38, 0.26, "Pencegahan Data Leakage", font_size=11.0, bold=True, color=GREEN)
    add_bullets(s4, 9.26, 3.50, 3.40, 1.16, [
        ("Rentang luas ", "(855 s.d. 21.947 px²) hanya dari split train."),
        ("Grid search 60 train ", "(margin ΔF1 ≥ 0,02) → uji hold-out 1×."),
    ], font_size=10.0, space_after=3)

    add_rect(s4, 0.55, 5.88, 9.40, 0.86, UGM_GOLD_SOFT, border_color=UGM_GOLD, border_pt=1.3, rounded=True)
    add_textbox(s4, 0.75, 5.96, 9.02, 0.70,
                "Evaluasi Hungarian 1-to-1 Matching: Karena 144 dari 145 foto berisi 12 koin, menghitung selisih jumlah saja berisiko benar secara kebetulan. "
                "Prediksi dicocokkan satu per satu dengan pusat ground truth (jarak ≤ 0,5 × sisi terpendek) untuk Precision, Recall, dan F1-score.",
                font_size=10.4, color=TEXT_DARK, line_spacing=1.18)

    set_notes(s4, """[03:00 s.d. 03:45 | Metodologi & Pipeline | Intonasi: runtut, jernih, tempo terjaga]
Berikut arsitektur pipeline yang dirancang, terdiri atas enam tahap utama dari input citra hingga evaluasi, dilengkapi siklus umpan balik di bagian atas untuk perbaikan metode.
Pada tahap preprocessing, setiap foto 12 megapiksel diperkecil ke sisi terpanjang 800 piksel menggunakan PIL LANCZOS agar skala morfologi seragam dan komputasi lebih cepat. Citra kemudian dikonversi ke grayscale, dihaluskan dengan Gaussian blur (sigma = 1,5), lalu dibersihkan melalui morphological opening (r = 3) untuk memutus noise tipis, fill holes untuk menutup lubang di dalam koin, serta penghapusan fragmen kecil.
Untuk mencegah data leakage, batas luas koin (855 sampai 21.947 piksel persegi) dan parameter tuning hanya menggunakan data train. Karena 144 dari 145 foto berisi 12 koin, evaluasi menggunakan Hungarian 1-to-1 matching agar deteksi palsu tidak menutupi koin yang terlewat.""")

    # =========================================================================
    # SLIDE 5: EVOLUSI 4 METODE M1 s.d. M4 (03:45 s.d. 05:00)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_ugm_header(s5, 5, "SEGMEN 4B  •  METODE INTI M1 s.d. M4",
                   "4 Metode Progresif: Setiap Masalah Melahirkan Solusi",
                   "Disusun secara progresif untuk melihat kontribusi setiap tahap terhadap masalah segmentasi.",
                   accent=ORANGE, badge_bg=ORANGE_SOFT)

    methods = [
        ("M1", "Otsu Global", "Baseline", UGM_BLUE, UGM_BLUE_SOFT,
         "Global thresholding (Otsu, 1979) + polaritas tepi.",
         "Cepat dan sederhana, tetapi langsung gagal saat terkena bayangan."),
        ("M2", "Local Adaptive", "Atasi M1", UGM_GOLD_DARK, UGM_GOLD_SOFT,
         "threshold_local Gaussian (block=151, offset=0,03).",
         "Recall naik tinggi, tetapi tekstur karpet menjadi puluhan objek palsu."),
        ("M3", "Adaptive + Shape", "Atasi M2", PURPLE, PURPLE_SOFT,
         "Shape filtering M2: luas (train), solidity ≥ 0,85, eccentricity ≤ 0,90.",
         "Precision 97,7%, tetapi gagal total (0) saat polaritas terbalik."),
        ("M4 ★", "Dual-Polarity", "Umpan Balik", GREEN, GREEN_SOFT,
         "Local thresholding + shape filtering terang & gelap (overlap ≤ 0,30).",
         "Tahan polaritas terbalik dan latar hitam putih tanpa ML."),
    ]
    for idx, (code, name, tag, col, bg, idea, outcome) in enumerate(methods):
        lx = 0.55 + idx * 3.12
        add_rect(s5, lx, 1.50, 2.88, 3.20, WHITE, border_color=col if idx == 3 else BORDER,
                 border_pt=2.0 if idx == 3 else 1.0, rounded=True)
        add_rect(s5, lx, 1.50, 2.88, 0.74, col)
        add_textbox(s5, lx + 0.12, 1.54, 1.05, 0.36, code, font_size=17.5, bold=True, color=WHITE)
        add_pill(s5, lx + 1.48, 1.58, 1.28, 0.25, tag, WHITE, col, font_size=8.6)
        add_textbox(s5, lx + 0.12, 1.90, 2.64, 0.28, name, font_size=12.5, bold=True, color=WHITE)

        add_textbox(s5, lx + 0.12, 2.32, 2.64, 1.08, idea, font_size=11.0, color=TEXT_DARK, line_spacing=1.18)
        add_rect(s5, lx + 0.10, 3.46, 2.68, 1.12, bg, rounded=True)
        add_textbox(s5, lx + 0.18, 3.54, 2.52, 0.98, outcome, font_size=10.5, color=TEXT_BODY, line_spacing=1.18)

        if idx < 3:
            add_textbox(s5, lx + 2.88, 2.85, 0.24, 0.40, "→", font_size=18, bold=True, color=UGM_BLUE, align=PP_ALIGN.CENTER)

    add_rect(s5, 0.55, 4.90, 9.40, 1.84, UGM_BLUE_SOFT, border_color=BORDER, rounded=True)
    add_textbox(s5, 0.75, 5.00, 9.0, 0.30, "Eksperimen Pembanding Lain:",
                font_size=12.0, bold=True, color=UGM_BLUE)
    add_bullets(s5, 0.75, 5.34, 9.0, 1.32, [
        ("Adaptive + Watershed (MAE = 67,1; F1 = 0,217): ", "memicu over-segmentation masif pada tekstur latar karena koin jarang bersentuhan."),
        ("Otsu + shape filtering (F1 = 0,574) & M3 + morphological closing (F1 = 0,691): ", "keduanya masih di bawah M3 (F1 = 0,731), sehingga dicatat sebagai pembanding."),
    ], font_size=10.8, space_after=6)

    set_notes(s5, """[03:45 s.d. 05:00 | Metode Inti M1 sampai M4 | Intonasi: mengalir progresif dari M1 menuju M4]
Keempat metode inti disusun secara progresif untuk menjawab kelemahan tahap sebelumnya.
M1, Otsu global thresholding, berperan sebagai baseline yang cepat dan sederhana, tetapi langsung gagal ketika citra terkena bayangan.
M2, local adaptive thresholding, menggunakan threshold_local Gaussian (block size 151, offset 0,03) yang menghitung ambang berbeda di tiap area lokal. Recall meningkat tinggi, namun tekstur karpet ikut terdeteksi sebagai puluhan objek palsu. Sebagai pembanding, saya juga menguji Watershed, tetapi memicu over-segmentation pada tekstur latar hingga MAE melonjak ke 67,1; begitu pula Otsu dengan shape filtering serta morphological closing yang hasilnya masih di bawah M3.
M3, adaptive dengan shape filtering, menyaring hasil M2 berdasarkan rentang luas dari train, solidity minimal 0,85, dan eccentricity maksimal 0,90. Precision naik tajam ke 97,7%, namun beberapa foto justru terdeteksi nol koin.
Dari temuan tersebut lahirlah M4, dual-polarity adaptive dengan shape filtering, yang memproses kandidat koin terang dan gelap sekaligus, lalu menggabungkannya dari solidity tertinggi dengan batas overlap maksimal 0,30, sepenuhnya berbasis pengolahan citra klasik tanpa machine learning.""")

    # =========================================================================
    # SLIDE 6: TRANSISI DEMO PROGRAM (05:00 s.d. 07:30)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_ugm_header(s6, 6, "SEGMEN 5  •  DEMONSTRASI PROGRAM",
                   "Demonstrasi Program pada Notebook (Eksekusi ~7 Detik)",
                   "Menjalankan Cell 29 pada 2 foto hold-out kontras: kondisi bersih (IMG_5056) vs berbayangan (IMG_5049).",
                   accent=ORANGE, badge_bg=ORANGE_SOFT)

    add_image_fit(s6, HASIL / "08_demo_video_2citra.png", 0.55, 1.48, 12.23, 3.22)

    add_rect(s6, 0.55, 4.90, 4.58, 1.84, GREEN_SOFT, border_color=GREEN, rounded=True)
    add_textbox(s6, 0.72, 5.00, 4.25, 0.28, "Contoh 1: Kondisi Bersih (IMG_5056)", font_size=11.8, bold=True, color=GREEN)
    add_textbox(s6, 0.72, 5.34, 4.25, 1.28,
                "• GT = 12 koin\n• M1: 11/12  |  M2: 59 objek (noise karpet)\n• M3 & M4: tepat 12/12 koin\n• Equivalent diameter rata-rata: 77,2 px",
                font_size=10.5, color=TEXT_DARK, line_spacing=1.24)

    add_rect(s6, 5.33, 4.90, 4.62, 1.84, ORANGE_SOFT, border_color=ORANGE, border_pt=1.3, rounded=True)
    add_textbox(s6, 5.50, 5.00, 4.28, 0.28, "Contoh 2: Berbayangan (IMG_5049)", font_size=11.8, bold=True, color=ORANGE)
    add_textbox(s6, 5.50, 5.34, 4.28, 1.28,
                "• GT = 12 koin (separuh tertutup bayangan)\n• M1: 1 (TP=0)  |  M2: 27 (TP=2)\n• M3: 0/12 (gagal total)\n• M4 Dual-Polarity: 10/12 pulih (d = 83,7 px)",
                font_size=10.5, bold=False, color=TEXT_DARK, line_spacing=1.24)

    set_notes(s6, """[05:00 s.d. 07:30 | Demonstrasi Program | Intonasi: semangat mengajak]
Agar tidak hanya melihat hasil di slide, mari kita buka notebook final koin_counting_ramping.ipynb dan jalankan programnya secara langsung pada dua foto hold-out yang kontras.
[PINDAH KE JUPYTER / COLAB DI 05:15]
[05:15 s.d. 05:45 | Cell 4 & Cell 15]
Pada Cell 4, seluruh parameter utama disimpan terpusat: MAX_SIDE = 800, SIGMA = 1,5, BLOCK_SIZE = 151, OFFSET = 0,03, dan OVERLAP_MAX = 0,30. Kemudian pada Cell 15 terdapat fungsi inti M4, seg_adaptif_dual_bentuk, yang menjalankan pembersihan morfologi dan shape filtering pada dua polaritas, mengurutkan kandidat dari solidity tertinggi, lalu membuang duplikat yang tumpang tindih.
[05:45 s.d. 06:05 | Run Cell 29]
Sekarang saya jalankan Cell 29. Program memproses dua foto uji hold-out, yaitu IMG_5056 yang bersih dan IMG_5049 yang berbayangan, menggunakan M1 sampai M4 sekaligus menghitung jumlah dan equivalent diameter rata-ratanya. Dalam beberapa detik, hasilnya langsung tampil.
[06:05 s.d. 07:05 | Bedah Output Cell 29]
Pada baris atas (IMG_5056 dengan 12 koin), M1 mendeteksi 11 dari 12 koin, M2 melonjak menjadi 59 objek akibat tekstur karpet, sedangkan M3 dan M4 mendeteksi tepat 12 dari 12 koin dengan equivalent diameter rata-rata 77,2 piksel.
Sementara pada baris bawah (IMG_5049) yang tertutup bayangan, M1 gagal dengan TP = 0, M2 hanya TP = 2, dan M3 mendeteksi nol koin. Pada panel paling kanan, M4 Dual-Polarity berhasil memulihkan 10 dari 12 koin dengan kontur rapi dan equivalent diameter rata-rata 83,7 piksel.
[07:05 s.d. 07:30 | Cell 27]
Seluruh 145 citra, grid search pada 60 citra latih, serta evaluasi hold-out 43 citra di Cell 27 sudah diverifikasi melalui Restart and Run All tanpa error, lengkap dengan berkas CSV dan visualisasi di folder hasil/. Mari kita kembali ke slide untuk membahas evaluasi lengkapnya.""")

    # =========================================================================
    # SLIDE 7: HASIL HOLD-OUT 43 CITRA (07:30 s.d. 08:05)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_ugm_header(s7, 7, "SEGMEN 6A  •  HASIL & EVALUASI HOLD-OUT",
                   "Hasil Uji Hold-out (43 Citra): F1 Meningkat 0,533 → 0,814",
                   "Evaluasi bebas data leakage pada gabungan split valid (29) + test (14) dengan peningkatan konsisten.",
                   accent=GREEN, badge_bg=GREEN_SOFT)

    add_image_fit(s7, HASIL / "04_prediksi_vs_gt.png", 0.55, 1.48, 12.23, 3.04)

    rows_data = [
        ["Metode (Hold-out 43 Citra)", "MAE", "Bias", "%Tepat", "Prec", "Rec", "F1"],
        ["M1 Otsu global thresholding", "5,28", "-0,21", "9,3%", "0,538", "0,529", "0,533"],
        ["M2 Local adaptive thresholding", "21,67", "+21,63", "4,7%", "0,283", "0,801", "0,418"],
        ["M3 Adaptive + shape filtering", "4,79", "-4,74", "14,0%", "0,977", "0,584", "0,731"],
        ["M4 Dual-polarity + shape filtering", "3,26", "-2,79", "20,9%", "0,920", "0,702", "0,796"],
        ["M4 Tuned (σ=3,0, b=151, off=0,03) ★", "2,79", "-2,09", "23,3%", "0,902", "0,742", "0,814"],
    ]
    tbl = s7.shapes.add_table(6, 7, Inches(0.55), Inches(4.68), Inches(9.40), Inches(2.08)).table
    for ci, cw in enumerate([3.94, 0.88, 0.90, 0.94, 0.92, 0.90, 0.92]):
        tbl.columns[ci].width = Inches(cw)

    for ri, row in enumerate(rows_data):
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if ri == 0:
                cell.fill.fore_color.rgb = UGM_BLUE
            elif ri == 5:
                cell.fill.fore_color.rgb = GREEN_SOFT
            elif ri == 4:
                cell.fill.fore_color.rgb = UGM_BLUE_SOFT
            else:
                cell.fill.fore_color.rgb = WHITE if ri % 2 == 1 else SURFACE_ALT
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val; r.font.name = FONT_MAIN; r.font.size = Pt(10.5)
            r.font.bold = (ri in (0, 5) or (ri == 3 and ci == 4) or ci == 6)
            r.font.color.rgb = WHITE if ri == 0 else (GREEN if ri == 5 and ci in (0, 1, 5, 6) else TEXT_DARK)

    set_notes(s7, """[07:30 s.d. 08:05 | Hasil Hold-out | Intonasi: semangat, tegas, mudah diikuti]
Berikut hasil evaluasi lengkap pada 43 citra hold-out yang benar-benar bebas data leakage. Pada grafik di bagian atas, distribusi prediksi M2 melambung tinggi karena noise latar, sementara M3 dan M4 jauh lebih rapat di sekitar ground truth 12 koin.
Pada tabel di bawah, M1 memperoleh F1 = 0,533 dan M2 di 0,418. M3 meningkatkan Precision menjadi 97,7% dengan F1 = 0,731, lalu M4 Dual-Polarity naik ke 0,796 dengan MAE = 3,26. Setelah parameter tuning pada data latih di baris terakhir, F1 hold-out mencapai 0,814 dengan MAE = 2,79, Precision 90,2%, dan Recall 74,2%.""")

    # =========================================================================
    # SLIDE 8: MOMEN EUREKA! DIAGNOSIS M3 -> M4 (08:05 s.d. 08:40)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_ugm_header(s8, 8, "SEGMEN 6B  •  DIAGNOSIS KEGAGALAN M3 → M4",
                   "Diagnosis Kegagalan: Mengapa M3 Mendeteksi 0 Koin?",
                   "Bayangan HP menurunkan intensitas rata-rata di bawah tepi citra → polaritas terbalik → M3 mensegmentasi bayangan.",
                   accent=ORANGE, badge_bg=ORANGE_SOFT)

    add_image_fit(s8, HASIL / "06_diagnosis_penolakan.png", 0.55, 1.48, 8.35, 4.78)
    add_textbox(s8, 0.55, 6.32, 9.40, 0.44,
                "Baris atas: M3 mendeteksi 0 koin (kontur merah melingkari bayangan HP/karpet). Baris bawah: M4 langsung menemukan 11 s.d. 12 dari 12 koin.",
                font_size=10.0, italic=True, color=TEXT_MUTED, align=PP_ALIGN.LEFT)

    eurekas = [
        ("16 → 0 Citra", "Gagal Total (pred=0) Teratasi 100%", GREEN, GREEN_SOFT,
         "Pada 63 citra polaritas=False, median deteksi naik dari 2 (M3) ke 6 koin (M4)."),
        ("23,5% → 6,6%", "Koin Hilang di Pusat Turun Drastis", ORANGE, ORANGE_SOFT,
         "Pada 1.224 koin latih, kasus tanpa komponen di pusat turun 16,9 poin persen."),
        ("54,1% → 66,2%", "Koin Latih Lolos Shape Filtering", UGM_BLUE, UGM_BLUE_SOFT,
         "Bukti dampak siklus umpan balik dari evaluasi menuju perbaikan metode."),
    ]
    for i, (big, sub, col, bg, desc) in enumerate(eurekas):
        ty = 1.48 + i * 1.09
        add_rect(s8, 9.10, ty, 3.68, 1.00, bg, border_color=col, border_pt=1.2, rounded=True)
        add_textbox(s8, 9.24, ty + 0.04, 2.20, 0.34, big, font_size=16.0, bold=True, color=col)
        add_textbox(s8, 9.24, ty + 0.36, 3.42, 0.24, sub, font_size=9.8, bold=True, color=TEXT_DARK)
        add_textbox(s8, 9.24, ty + 0.58, 3.42, 0.40, desc, font_size=8.8, color=TEXT_BODY, line_spacing=1.12)

    set_notes(s8, """[08:05 s.d. 08:40 | Diagnosis Kegagalan M3 ke M4 | Intonasi: antusias dan fokus pada temuan utama]
Bagian ini menjadi temuan kunci dari analisis kegagalan. Mengapa M3 bisa mendeteksi nol koin pada 16 foto seperti contoh pada baris atas?
[Jeda 1 detik]
Ketika mask-nya diperiksa, penyebabnya langsung terlihat jelas. Kontur merah di sisi kanan atas sebenarnya melingkari bayangan HP. Bayangan tersebut menurunkan intensitas rata-rata citra hingga lebih gelap daripada tepi foto, sehingga fungsi polaritas_terang() terbalik dan M3 justru menganggap bayangan sebagai objek koin.
Ketika M4 Dual-Polarity diterapkan pada tiga foto yang sama di baris bawah, deteksinya langsung meningkat dari 0/12 menjadi 12/12, 11/12, dan 11/12. Kasus gagal total turun dari 16 menjadi nol, dan koin yang hilang di pusat turun dari 23,5% menjadi 6,6%.""")

    # =========================================================================
    # SLIDE 9: PARAMETER TUNING σ=3,0 & STABILITAS CAHAYA (08:40 s.d. 09:05)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_ugm_header(s9, 9, "SEGMEN 6C  •  PARAMETER TUNING & UJI KONDISI",
                   "Parameter Tuning (σ = 3,0) & Stabilitas Pencahayaan",
                   "Grid search 24 kombinasi pada 60 citra latih acak (margin ≥ 0,02) tergeneralisasi baik ke hold-out.",
                   accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT)

    add_rect(s9, 0.55, 1.50, 5.03, 5.24, WHITE, border_color=BORDER, rounded=True)
    add_rect(s9, 0.55, 1.50, 5.03, 0.44, UGM_BLUE)
    add_textbox(s9, 0.72, 1.58, 4.70, 0.30, "Grid Search M4 (60 Train Acak, seed=0)", font_size=12.8, bold=True, color=WHITE)

    add_bullets(s9, 0.72, 2.06, 4.70, 1.65, [
        ("Ruang uji: ", "σ ∈ {1,5; 3,0} × block ∈ {101..301} × off ∈ {0,03..0,07}."),
        ("Bawaan (σ=1,5): ", "F1 latih 0,782 → Hold-out 0,796."),
        ("Terbaik (σ=3,0, b=151, off=0,03): ", "F1 latih 0,805 (Δ=+0,023 ≥ 0,02) → Hold-out 0,814."),
    ], font_size=11.3, space_after=6)

    add_rect(s9, 0.72, 3.84, 4.69, 2.72, UGM_GOLD_SOFT, border_color=UGM_GOLD, border_pt=1.2, rounded=True)
    add_textbox(s9, 0.88, 3.94, 4.38, 0.28, "Mengapa σ = 3,0 Lebih Baik?", font_size=12.2, bold=True, color=UGM_GOLD_DARK)
    add_bullets(s9, 0.88, 4.28, 4.38, 2.18, [
        ("Ukiran logam & relief ", "lebih halus sehingga mask koin tidak retak di tepi."),
        ("Koin dwilogam 10 Baht ", "lebih menyatu utuh sehingga lolos solidity ≥ 0,85."),
        ("Offset besar (0,05 s.d. 0,07) ", "menurunkan F1 karena koin redup makin sulit lolos thresholding."),
    ], font_size=11.0, space_after=5)

    add_rect(s9, 5.80, 1.50, 6.98, 3.20, WHITE, border_color=BORDER, rounded=True)
    add_rect(s9, 5.80, 1.50, 6.98, 0.42, GREEN)
    add_textbox(s9, 5.96, 1.57, 6.66, 0.28, "Stabilitas M4 pada Variasi Cahaya (MAE 145 Citra)", font_size=12.5, bold=True, color=WHITE)

    add_textbox(s9, 5.94, 2.00, 3.30, 0.24, "1. Tingkat Kecerahan:", font_size=10.5, bold=True, color=UGM_BLUE)
    t_br = [["Grup", "M1", "M2", "M3", "M4★"], ["Gelap", "6,98", "32,96", "5,55", "3,61"],
            ["Sedang", "5,13", "16,25", "5,67", "3,52"], ["Terang", "4,23", "20,04", "4,23", "2,85"]]
    tb1 = s9.shapes.add_table(4, 5, Inches(5.94), Inches(2.28), Inches(3.28), Inches(2.26)).table
    for ri, row in enumerate(t_br):
        for ci, val in enumerate(row):
            c = tb1.cell(ri, ci); c.vertical_anchor = MSO_ANCHOR.MIDDLE; c.fill.solid()
            c.fill.fore_color.rgb = UGM_BLUE if ri == 0 else (GREEN_SOFT if ci == 4 else (WHITE if ri % 2 == 1 else SURFACE_ALT))
            p = c.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val; r.font.name = FONT_MAIN; r.font.size = Pt(9.8)
            r.font.bold = (ri == 0 or ci == 4); r.font.color.rgb = WHITE if ri == 0 else (GREEN if ci == 4 else TEXT_DARK)

    add_textbox(s9, 9.38, 2.00, 3.28, 0.24, "2. Gradien Pencahayaan:", font_size=10.5, bold=True, color=UGM_BLUE)
    t_lg = [["Grup", "M1", "M2", "M3", "M4★"], ["Rata", "4,45", "22,82", "5,04", "3,29"],
            ["Miring", "7,40", "30,38", "4,98", "3,48"], ["Tak rata", "4,54", "16,27", "5,44", "3,23"]]
    tb2 = s9.shapes.add_table(4, 5, Inches(9.38), Inches(2.28), Inches(3.26), Inches(2.26)).table
    for ri, row in enumerate(t_lg):
        for ci, val in enumerate(row):
            c = tb2.cell(ri, ci); c.vertical_anchor = MSO_ANCHOR.MIDDLE; c.fill.solid()
            c.fill.fore_color.rgb = UGM_BLUE if ri == 0 else (GREEN_SOFT if ci == 4 else (WHITE if ri % 2 == 1 else SURFACE_ALT))
            p = c.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val; r.font.name = FONT_MAIN; r.font.size = Pt(9.8)
            r.font.bold = (ri == 0 or ci == 4); r.font.color.rgb = WHITE if ri == 0 else (GREEN if ci == 4 else TEXT_DARK)

    add_rect(s9, 5.80, 4.90, 4.15, 1.84, GREEN_SOFT, border_color=GREEN, rounded=True)
    add_textbox(s9, 5.98, 5.02, 3.80, 0.30, "Ringkasan Uji Kondisi:", font_size=12.0, bold=True, color=GREEN)
    add_textbox(s9, 5.98, 5.36, 3.80, 1.28,
                "M4 Dual-Polarity unggul konsisten dan paling stabil di semua kondisi (MAE 2,85 s.d. 3,61), sementara M1 Otsu melonjak ke 7,40 saat cahaya miring dan 6,98 pada foto gelap.",
                font_size=11.0, color=TEXT_DARK, line_spacing=1.22)

    set_notes(s9, """[08:40 s.d. 09:05 | Parameter Tuning & Uji Kondisi | Intonasi: jelas dan analitis]
Selanjutnya pada tahap parameter tuning, grid search terhadap 24 kombinasi pada 60 citra latih memilih sigma = 3,0, yang menaikkan F1 latih sebesar +0,023 melampaui ambang margin 0,02 dan meningkatkan F1 hold-out ke 0,814. Secara fisik, Gaussian blur yang sedikit lebih kuat meratakan ukiran logam dan menyatukan cincin dwilogam koin 10 Baht agar lolos syarat solidity.
Pada dua tabel di sebelah kanan, M4 Dual-Polarity juga paling stabil di semua tingkat kecerahan dengan MAE 2,85 sampai 3,61, maupun pada berbagai gradien pencahayaan dengan MAE 3,23 sampai 3,48.""")

    # =========================================================================
    # SLIDE 10: PENGUKURAN UKURAN OBJEK (09:05 s.d. 09:30)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_ugm_header(s10, 10, "SEGMEN 6D  •  FITUR PENGUKURAN OBJEK",
                   "Tidak Hanya Menghitung: Akurasi Pengukuran Ukuran Koin",
                   "Equivalent diameter, luas, dan perimeter dari 1.166 koin yang terdeteksi benar oleh M4.",
                   accent=PURPLE, badge_bg=PURPLE_SOFT)

    add_image_fit(s10, HASIL / "07_analisis_ukuran_koin.png", 0.55, 1.48, 12.23, 3.18)

    m_cards = [
        ("r = 0,9414", "Korelasi Pred vs GT", UGM_BLUE, UGM_BLUE_SOFT),
        ("MAE = 3,88%", "Relative Error Rendah", GREEN, GREEN_SOFT),
        ("Bias = -1,40%", "Mendekati Nol", PURPLE, PURPLE_SOFT),
        ("4.194 px² / 252 px", "Median Luas & Perim.", ORANGE, ORANGE_SOFT),
    ]
    for i, (v, l, c, bg) in enumerate(m_cards):
        lx = 0.55 + i * 2.39
        add_rect(s10, lx, 4.85, 2.24, 0.96, bg, border_color=c, rounded=True)
        add_textbox(s10, lx + 0.06, 4.92, 2.12, 0.40, v, font_size=14.8, bold=True, color=c, align=PP_ALIGN.CENTER)
        add_textbox(s10, lx + 0.06, 5.36, 2.12, 0.36, l, font_size=9.5, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    add_rect(s10, 0.55, 5.94, 9.40, 0.80, SURFACE_ALT, border_color=BORDER, rounded=True)
    add_textbox(s10, 0.72, 6.02, 9.06, 0.64,
                "Catatan Kalibrasi: Dataset publik tidak menyertakan objek acuan skala fisik (mm), sehingga seluruh ukuran dilaporkan secara relatif dalam satuan piksel pada skala standar 800 px.",
                font_size=10.5, italic=True, color=TEXT_MUTED, line_spacing=1.2)

    set_notes(s10, """[09:05 s.d. 09:30 | Pengukuran Ukuran | Intonasi: tenang, jelas, dan transparan]
Untuk 1.166 koin yang terdeteksi benar oleh M4, nilai equivalent diameter hasil prediksi menempel rapat pada garis ideal y = x di sisi kiri, dengan korelasi r = 0,9414, relative error hanya 3,88%, dan bias -1,40% karena morphological opening mengikis tipis tepi mask koin, dengan median luas 4.194 piksel persegi serta perimeter 252 piksel. Karena dataset tidak menyertakan objek kalibrasi fisik, seluruh ukuran dilaporkan secara transparan dalam satuan piksel.""")

    # =========================================================================
    # SLIDE 11: KASUS GAGAL & KETERBATASAN (09:30 s.d. 10:05)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_ugm_header(s11, 11, "SEGMEN 7A  •  ANALISIS KASUS GAGAL & BATASAN",
                   "Analisis Kasus Gagal dan Keterbatasan M4",
                   "Tiga kasus gagal terburuk per metode dan distribusi penyebab penolakan pada M4.",
                   accent=RED, badge_bg=RED_SOFT)

    add_image_fit(s11, HASIL / "05_kasus_gagal.png", 0.55, 1.48, 7.80, 4.76)
    add_textbox(s11, 0.55, 6.32, 9.40, 0.44,
                "3 kasus gagal terburuk setiap metode (kontur kuning = prediksi, kotak merah = GT). Kolom kanan (M4): latar kucing hitam putih & bayangan tajam.",
                font_size=9.8, italic=True, color=TEXT_MUTED, align=PP_ALIGN.LEFT)

    add_rect(s11, 8.56, 1.48, 4.22, 3.22, WHITE, border_color=BORDER, rounded=True)
    add_rect(s11, 8.56, 1.48, 4.22, 0.38, RED)
    add_textbox(s11, 8.70, 1.54, 3.94, 0.26, "Distribusi 1.224 Koin Latih pada M4", font_size=11.5, bold=True, color=WHITE)

    bars11 = [
        ("Diterima benar", 66.18, GREEN),
        ("Solidity rendah (< 0,85)", 21.08, RED),
        ("Tak ada komponen di pusat", 6.62, ORANGE),
        ("Terlalu kecil", 4.90, UGM_GOLD_DARK),
        ("Terlalu besar / lonjong", 1.23, TEXT_MUTED),
    ]
    for i, (lbl, pct, col) in enumerate(bars11):
        ty = 1.94 + i * 0.39
        add_textbox(s11, 8.70, ty, 3.00, 0.20, lbl, font_size=9.4, bold=(i in (0, 1)), color=TEXT_DARK)
        add_textbox(s11, 11.75, ty, 0.88, 0.20, f"{pct:.1f}%".replace(".", ","), font_size=9.4, bold=True, color=col, align=PP_ALIGN.RIGHT)
        add_rect(s11, 8.70, ty + 0.21, 3.92, 0.11, SURFACE_ALT, border_color=BORDER, rounded=True)
        add_rect(s11, 8.70, ty + 0.21, max(0.08, 3.92 * (pct / 100.0)), 0.11, col, rounded=True)

    add_rect(s11, 8.70, 3.94, 3.92, 0.66, RED_SOFT, border_color=RED, rounded=True)
    add_textbox(s11, 8.80, 3.99, 3.72, 0.56,
                "Penyebab utama: bayangan tajam membelah koin (21,1% solidity rendah), motif kucing hitam putih, dan label noise pada valid/IMG_5075.",
                font_size=8.8, color=TEXT_DARK, line_spacing=1.15)

    set_notes(s11, """[09:30 s.d. 10:05 | Kasus Gagal & Keterbatasan | Intonasi: objektif, tenang, dan reflektif]
Tentu M4 belum sepenuhnya sempurna, dan analisis kegagalan ini memberi wawasan penting tentang keterbatasannya. Pada kolom paling kanan gambar di sebelah kiri, M4 masih kesulitan saat menghadapi kain bermotif kucing hitam putih berkontras ekstrem serta bayangan tajam yang membelah koin di tengah.
Grafik di sebelah kanan menunjukkan penyebab utamanya secara kuantitatif: sisa kegagalan terbesar M4 adalah solidity rendah sebesar 21,1%. Koin sebenarnya terdeteksi sebagian, tetapi bentuknya terpotong sehingga ditolak oleh shape filtering, ditambah satu kasus label noise pada valid/IMG_5075.""")

    # =========================================================================
    # SLIDE 12: KESIMPULAN & PENGEMBANGAN (10:05 s.d. 10:35)
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_ugm_header(s12, 12, "SEGMEN 7B  •  KESIMPULAN & PENGEMBANGAN",
                   "Kesimpulan Utama dan Arah Pengembangan Berikutnya",
                   "Menjawab seluruh pertanyaan analisis sekaligus membuka arah peningkatan dari 21,1% kendala tersisa.",
                   accent=GREEN, badge_bg=GREEN_SOFT)

    add_rect(s12, 0.55, 1.50, 4.70, 5.24, WHITE, border_color=GREEN, border_pt=1.3, rounded=True)
    add_rect(s12, 0.55, 1.50, 4.70, 0.44, GREEN)
    add_textbox(s12, 0.72, 1.58, 4.38, 0.28, "3 Kesimpulan Utama", font_size=13.0, bold=True, color=WHITE)

    concs = [
        ("1. M4 Dual-Polarity Unggul Konsisten",
         "Hold-out 43 citra: F1 = 0,796 (MAE 3,26) → naik ke F1 = 0,814 (MAE 2,79; P=0,902; R=0,742) setelah tuning σ = 3,0."),
        ("2. Umpan Balik Diagnosis Berdampak Nyata",
         "Mengatasi polaritas terbalik menurunkan gagal total 16 → 0 dan koin hilang di pusat 23,5% → 6,6%."),
        ("3. Pengukuran Ukuran Akurat Secara Relatif",
         "Pada 1.166 koin: korelasi equivalent diameter r = 0,9414 & relative error 3,88% (satuan piksel)."),
    ]
    for i, (ct, cb) in enumerate(concs):
        ty = 2.08 + i * 1.50
        add_rect(s12, 0.72, ty, 4.36, 1.36, GREEN_SOFT if i == 0 else SURFACE_ALT, border_color=BORDER, rounded=True)
        add_textbox(s12, 0.86, ty + 0.08, 4.08, 0.28, ct, font_size=11.5, bold=True, color=GREEN if i == 0 else UGM_BLUE)
        add_textbox(s12, 0.86, ty + 0.38, 4.08, 0.90, cb, font_size=10.5, color=TEXT_BODY, line_spacing=1.18)

    add_rect(s12, 5.50, 1.50, 7.28, 3.20, WHITE, border_color=ORANGE, border_pt=1.3, rounded=True)
    add_rect(s12, 5.50, 1.50, 7.28, 0.44, ORANGE)
    add_textbox(s12, 5.68, 1.58, 6.92, 0.28, "3 Arah Pengembangan untuk Sisa 21,1% Solidity Rendah", font_size=12.8, bold=True, color=WHITE)

    ideas = [
        ("A. Koreksi Latar\n(Top-Hat / Rolling-Ball)",
         "Meratakan gradasi bayangan dan cahaya miring sebelum thresholding agar koin tetap utuh."),
        ("B. Ruang Warna\nHSV / CIELAB",
         "Memanfaatkan saturasi dan kromatisitas untuk memisahkan kilap logam dari latar merah dan bayangan."),
        ("C. Hough Circle +\nObjek Skala Fisik",
         "Mendeteksi busur tepi koin terpotong bayangan serta kalibrasi skala agar ukuran keluar dalam mm."),
    ]
    for i, (it, ib) in enumerate(ideas):
        ix = 5.66 + i * 2.36
        add_rect(s12, ix, 2.08, 2.24, 2.46, ORANGE_SOFT if i == 2 else SURFACE_ALT, border_color=BORDER, rounded=True)
        add_textbox(s12, ix + 0.10, 2.16, 2.04, 0.52, it, font_size=10.8, bold=True, color=ORANGE, line_spacing=1.12)
        add_textbox(s12, ix + 0.10, 2.74, 2.04, 1.72, ib, font_size=9.8, color=TEXT_BODY, line_spacing=1.18)

    add_rect(s12, 5.50, 4.90, 4.45, 1.84, UGM_BLUE_SOFT, border_color=UGM_BLUE, rounded=True)
    add_rect(s12, 5.50, 4.90, 0.10, 1.84, UGM_GOLD)
    add_textbox(s12, 5.74, 5.02, 4.08, 0.30, "Catatan Metodologis:", font_size=11.8, bold=True, color=UGM_BLUE)
    add_textbox(s12, 5.74, 5.36, 4.08, 1.28,
                "Bukan sekadar mengejar skor tinggi, melainkan memahami mengapa metode bekerja, kapan gagal, dan bagaimana bukti kegagalan menuntun perbaikan nyata.",
                font_size=10.8, italic=True, color=TEXT_DARK, line_spacing=1.22)

    set_notes(s12, """[10:05 s.d. 10:35 | Kesimpulan & Pengembangan | Intonasi: hangat, mantap, optimis]
Sebagai penutup, terdapat tiga kesimpulan utama dari eksperimen ini.
Pertama, M4 Dual-Polarity unggul secara konsisten pada uji hold-out hingga mencapai F1 = 0,814 dengan MAE = 2,79, serta stabil pada berbagai variasi pencahayaan.
Kedua, analisis kegagalan terbukti sangat menentukan: mengidentifikasi masalah polaritas terbalik langsung menurunkan kasus gagal total dari 16 menjadi nol.
Ketiga, pengukuran ukuran koin akurat secara relatif dengan korelasi r = 0,941 dan relative error 3,88%.
Untuk mengatasi sisa 21,1% kasus solidity rendah, tiga arah pengembangan berikutnya adalah koreksi latar top-hat atau rolling-ball sebelum thresholding, pemanfaatan ruang warna HSV atau CIELAB untuk memisahkan kilap logam dari bayangan, serta Hough Circle Transform bersama objek kalibrasi fisik agar ukuran dapat dinyatakan dalam milimeter.""")

    # =========================================================================
    # SLIDE 13: REFERENSI, KREDIT, & PENUTUP (10:35 s.d. 10:55)
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_ugm_header(s13, 13, "SEGMEN 8  •  REFERENSI & KREDIT",
                   "Referensi, Kredit Dataset, & Repository Terbuka",
                   "Seluruh kode, notebook final, laporan, dan visualisasi tersedia untuk diperiksa ulang.",
                   accent=UGM_BLUE, badge_bg=UGM_BLUE_SOFT)

    add_rect(s13, 0.55, 1.50, 12.23, 3.20, WHITE, border_color=BORDER, rounded=True)
    add_textbox(s13, 0.76, 1.60, 11.8, 0.30, "Daftar Referensi Utama", font_size=13.5, bold=True, color=UGM_BLUE)
    refs = [
        ("Dataset Utama (CC BY 4.0): ",
         "TryAnnotation. (2025). Coins Counting Computer Vision Dataset [v1 'Roboflow Instant 1 [Eval]']. Roboflow Universe. https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1 (diakses 27 Nov 2026)."),
        ("Otsu Thresholding: ",
         "Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. IEEE Trans. Systems, Man, and Cybernetics, 9(1), hal. 62 s.d. 66."),
        ("scikit-image: ",
         "van der Walt, S., et al. (2014). scikit-image: image processing in Python. PeerJ, 2, e453."),
        ("SciPy & Hungarian Matching: ",
         "Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. Nature Methods, 17, hal. 261 s.d. 272."),
        ("Komputasi & Visualisasi: ",
         "Harris et al. (2020) NumPy (Nature, 585); Hunter (2007) Matplotlib (CiSE, 9(3)); Pillow (PIL)."),
    ]
    add_bullets(s13, 0.76, 1.96, 11.80, 2.66, refs, font_size=10.8, space_after=5, bullet_char="▪ ")

    add_rect(s13, 0.55, 4.90, 9.40, 1.84, UGM_BLUE, rounded=True)
    add_rect(s13, 0.55, 4.90, 0.12, 1.84, UGM_GOLD)
    add_textbox(s13, 0.85, 5.04, 5.75, 0.42, "Terima Kasih atas Perhatiannya", font_size=19, bold=True, color=WHITE)
    add_textbox(s13, 0.85, 5.54, 5.75, 0.98,
                "Juyus Muhammad Adinulhaq (25/572923/PPA/07202)\n"
                "Magister Ilmu Komputer, FMIPA Universitas Gadjah Mada\n"
                "Dosen Pengampu: Dr. Raden Sumiharto, S.Si., M.Kom.",
                font_size=10.8, color=UGM_BLUE_SOFT, line_spacing=1.24)

    add_rect(s13, 6.72, 5.26, 3.04, 1.12, UGM_GOLD, rounded=True)
    add_textbox(s13, 6.82, 5.36, 2.84, 0.28, "KODE & NOTEBOOK FINAL:", font_size=9.5, bold=True, color=UGM_BLUE, align=PP_ALIGN.CENTER)
    add_textbox(s13, 6.82, 5.66, 2.84, 0.62, "github.com/haqiqien/\ncoin-segmentation-dual-polarity",
                font_size=10.2, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    set_notes(s13, """[10:35 s.d. 10:55 | Referensi & Penutup | Intonasi: ramah, sopan, tersenyum]
Seluruh eksperimen ini mengacu pada dataset terbuka Coins Counting oleh TryAnnotation berlisensi CC BY 4.0, makalah Otsu 1979, serta pustaka scikit-image, SciPy, NumPy, dan Matplotlib. Kode dan notebook finalnya juga tersedia secara terbuka di repository GitHub saya.
Terima kasih banyak, Pak Raden dan teman-teman, atas perhatiannya. Mohon maaf apabila ada kekurangan. Wassalamu'alaikum warahmatullahi wabarakatuh.""")

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT_PPTX)
    print(f"BERHASIL membangun ulang {OUT_PPTX} (0 em-dash, 0 en-dash).")


if __name__ == "__main__":
    build_deck()
