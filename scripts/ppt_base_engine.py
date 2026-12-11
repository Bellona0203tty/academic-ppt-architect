"""
Academic PPT Base Engine (academic-ppt-architect)
Supports PUMC Red (协和红), PUMC Green (协和绿), and Light Blue (淡蓝色) themes
with automatic Chinese (微软雅黑) and English/Number (Times New Roman) font pairing.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

THEMES = {
    "pumc_red": {
        "name": "协和红 (PUMC Red)",
        "primary": RGBColor(0x99, 0x00, 0x00),
        "secondary": RGBColor(0xC5, 0x30, 0x30),
        "light": RGBColor(0xFD, 0xF2, 0xF2),
        "mid_bg": RGBColor(0xFA, 0xD7, 0xD7),
        "amber": RGBColor(0xB4, 0x53, 0x09),
        "hex_primary": "#990000",
        "hex_secondary": "#C53030",
    },
    "pumc_green": {
        "name": "协和绿 (PUMC Green)",
        "primary": RGBColor(0x1B, 0x5E, 0x20),
        "secondary": RGBColor(0x2E, 0x7D, 0x32),
        "light": RGBColor(0xF1, 0xF8, 0xF2),
        "mid_bg": RGBColor(0xD7, 0xEC, 0xDA),
        "amber": RGBColor(0xB4, 0x53, 0x09),
        "hex_primary": "#1B5E20",
        "hex_secondary": "#2E7D32",
    },
    "light_blue": {
        "name": "淡蓝色 (Light Blue)",
        "primary": RGBColor(0x1E, 0x4E, 0x8C),
        "secondary": RGBColor(0x31, 0x82, 0xCE),
        "light": RGBColor(0xEB, 0xF4, 0xFF),
        "mid_bg": RGBColor(0xD6, 0xE8, 0xFF),
        "amber": RGBColor(0xD9, 0x77, 0x06),
        "hex_primary": "#1E4E8C",
        "hex_secondary": "#3182CE",
    },
}

C_TEXT = RGBColor(0x1F, 0x29, 0x37)
C_MUTED = RGBColor(0x6B, 0x72, 0x80)
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)


class AcademicDeckBuilder:
    def __init__(self, theme_key="light_blue", sections=None):
        if theme_key not in THEMES:
            raise ValueError(f"Unknown theme '{theme_key}'. Choose from {list(THEMES.keys())}.")
        self.theme = THEMES[theme_key]
        self.sections = sections or [
            "1. 研究背景",
            "2. 方法设计",
            "3. 核心发现",
            "4. 讨论展望",
        ]
        self.prs = Presentation()
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)
        self.blank_layout = self.prs.slide_layouts[6]

    @staticmethod
    def add_mixed_runs(p, text, size_pt=14, bold=False, color=C_TEXT):
        """Assigns 微软雅黑 to Chinese characters and Times New Roman to ASCII/Latin/Numbers."""
        if not text:
            return
        segments = []
        curr = ""
        curr_is_ascii = None
        for ch in text:
            is_asc = ord(ch) < 128
            if curr_is_ascii is None:
                curr_is_ascii = is_asc
                curr = ch
            elif is_asc == curr_is_ascii:
                curr += ch
            else:
                segments.append((curr, curr_is_ascii))
                curr = ch
                curr_is_ascii = is_asc
        if curr:
            segments.append((curr, curr_is_ascii))

        for seg, is_asc in segments:
            run = p.add_run()
            run.text = seg
            run.font.size = Pt(size_pt)
            run.font.bold = bold
            run.font.color.rgb = color
            run.font.name = "Times New Roman" if is_asc else "微软雅黑"

    def new_slide(self):
        slide = self.prs.slides.add_slide(self.blank_layout)
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = C_WHITE
        return slide

    def add_cover_slide(self, top_tag, title, subtitle, meta_cards, footer_text):
        slide = self.new_slide()
        c_pri = self.theme["primary"]
        c_sec = self.theme["secondary"]
        c_lgt = self.theme["light"]
        c_mid = self.theme["mid_bg"]

        left_band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.45), Inches(7.5))
        left_band.fill.solid()
        left_band.fill.fore_color.rgb = c_pri
        left_band.line.fill.background()

        sub_band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), Inches(0), Inches(0.12), Inches(7.5))
        sub_band.fill.solid()
        sub_band.fill.fore_color.rgb = c_sec
        sub_band.line.fill.background()

        deco = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.8), Inches(-1.0), Inches(4.8), Inches(4.8))
        deco.fill.solid()
        deco.fill.fore_color.rgb = c_lgt
        deco.line.color.rgb = c_mid
        deco.line.width = Pt(1.5)

        tb_inst = slide.shapes.add_textbox(Inches(1.15), Inches(1.05), Inches(9.5), Inches(0.45))
        self.add_mixed_runs(tb_inst.text_frame.paragraphs[0], top_tag, size_pt=13, bold=True, color=c_sec)

        tb_main = slide.shapes.add_textbox(Inches(1.15), Inches(1.85), Inches(10.8), Inches(1.8))
        tf_main = tb_main.text_frame
        tf_main.word_wrap = True
        p_m = tf_main.paragraphs[0]
        p_m.line_spacing = 1.2
        self.add_mixed_runs(p_m, title, size_pt=28, bold=True, color=c_pri)

        tb_sub = slide.shapes.add_textbox(Inches(1.15), Inches(3.75), Inches(10.5), Inches(0.85))
        tf_sub = tb_sub.text_frame
        tf_sub.word_wrap = True
        p_s = tf_sub.paragraphs[0]
        p_s.line_spacing = 1.15
        self.add_mixed_runs(p_s, subtitle, size_pt=14, bold=False, color=C_MUTED)

        hr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.78), Inches(4.5), Inches(0.04))
        hr.fill.solid()
        hr.fill.fore_color.rgb = c_sec
        hr.line.fill.background()

        for idx, (k, v) in enumerate(meta_cards):
            bx = 1.15 + idx * 3.55
            self.add_diagram_box(slide, bx, 5.15, 3.3, 0.85, fill_rgb=c_lgt, border_rgb=c_mid, line_w=1)
            self.add_box_text(slide, bx, 5.15, 3.3, 0.85, [
                (k, 10.5, False, C_MUTED),
                (v, 13, True, c_pri),
            ])

        tb_ft = slide.shapes.add_textbox(Inches(1.15), Inches(6.35), Inches(10.0), Inches(0.45))
        self.add_mixed_runs(tb_ft.text_frame.paragraphs[0], footer_text, size_pt=13, bold=False, color=C_TEXT)
        return slide

    def add_header(self, slide, active_idx, title_text, page_num, total_pages):
        """Adds top accent line, right-aligned progress breadcrumb, conclusion title, and page number."""
        c_pri = self.theme["primary"]
        c_mid = self.theme["mid_bg"]

        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = c_pri
        top_bar.line.fill.background()

        tb_nav = slide.shapes.add_textbox(Inches(5.2), Inches(0.16), Inches(7.7), Inches(0.32))
        tf_nav = tb_nav.text_frame
        tf_nav.word_wrap = False
        tf_nav.margin_left = tf_nav.margin_right = tf_nav.margin_top = tf_nav.margin_bottom = 0
        p_nav = tf_nav.paragraphs[0]
        p_nav.alignment = PP_ALIGN.RIGHT

        for idx, sec in enumerate(self.sections):
            is_act = idx == active_idx
            self.add_mixed_runs(
                p_nav,
                sec,
                size_pt=9.5,
                bold=is_act,
                color=c_pri if is_act else C_MUTED,
            )
            if idx < len(self.sections) - 1:
                self.add_mixed_runs(p_nav, "  >  ", size_pt=9.5, bold=False, color=C_BORDER)

        tb_title = slide.shapes.add_textbox(Inches(0.55), Inches(0.48), Inches(12.2), Inches(0.58))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_right = tf_title.margin_top = tf_title.margin_bottom = 0
        self.add_mixed_runs(tf_title.paragraphs[0], title_text, size_pt=19.5, bold=True, color=c_pri)

        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.12), Inches(12.23), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = c_mid
        line.line.fill.background()

        tb_pg = slide.shapes.add_textbox(Inches(12.0), Inches(7.12), Inches(0.85), Inches(0.25))
        tf_pg = tb_pg.text_frame
        tf_pg.margin_left = tf_pg.margin_right = tf_pg.margin_top = tf_pg.margin_bottom = 0
        p_pg = tf_pg.paragraphs[0]
        p_pg.alignment = PP_ALIGN.RIGHT
        self.add_mixed_runs(p_pg, f"{page_num} / {total_pages}", size_pt=9.5, bold=False, color=C_MUTED)

    def add_card(self, slide, left, top, width, height, title, bullets, accent_color=None, bg_color=None, title_size=13.5, body_size=12):
        accent = accent_color or self.theme["primary"]
        bg = bg_color or self.theme["light"]

        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.adjustments[0] = 0.04
        card.fill.solid()
        card.fill.fore_color.rgb = bg
        card.line.color.rgb = self.theme["mid_bg"]
        card.line.width = Pt(1)

        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.08), Inches(0.06), Inches(height - 0.16))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent
        bar.line.fill.background()

        tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.10), Inches(width - 0.28), Inches(height - 0.18))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.space_after = Pt(4)
        self.add_mixed_runs(p0, title, size_pt=title_size, bold=True, color=accent)

        for b in bullets:
            p = tf.add_paragraph()
            p.space_after = Pt(3.5)
            p.line_spacing = 1.15
            self.add_mixed_runs(p, "• " + b, size_pt=body_size, bold=False, color=C_TEXT)

    def add_diagram_box(self, slide, left, top, width, height, fill_rgb=None, border_rgb=None, line_w=1.2, rounded=True):
        fill = fill_rgb or self.theme["light"]
        shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
        shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
        if rounded:
            shp.adjustments[0] = 0.08
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
        if border_rgb is None:
            shp.line.fill.background()
        else:
            shp.line.color.rgb = border_rgb
            shp.line.width = Pt(line_w)
        return shp

    def add_box_text(self, slide, left, top, width, height, lines, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE):
        tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = valign
        tf.margin_left = Inches(0.06)
        tf.margin_right = Inches(0.06)
        tf.margin_top = Inches(0.04)
        tf.margin_bottom = Inches(0.04)
        for i, (txt, sz, bld, col) in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = 1.12
            self.add_mixed_runs(p, txt, size_pt=sz, bold=bld, color=col)

    def add_arrow(self, slide, left, top, width, height, direction="right", color=None):
        col = color or self.theme["secondary"]
        mp = {
            "right": MSO_SHAPE.RIGHT_ARROW,
            "down": MSO_SHAPE.DOWN_ARROW,
            "left": MSO_SHAPE.LEFT_ARROW,
            "up": MSO_SHAPE.UP_ARROW,
        }
        arr = slide.shapes.add_shape(mp[direction], Inches(left), Inches(top), Inches(width), Inches(height))
        arr.fill.solid()
        arr.fill.fore_color.rgb = col
        arr.line.fill.background()
        return arr

    def add_closing_slide(self, title_zh, subtitle_en, prompt_title, prompt_body, footer_text):
        slide = self.new_slide()
        c_pri = self.theme["primary"]
        c_sec = self.theme["secondary"]
        c_lgt = self.theme["light"]

        top_b = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        top_b.fill.solid()
        top_b.fill.fore_color.rgb = c_pri
        top_b.line.fill.background()

        left_b = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.45), Inches(7.5))
        left_b.fill.solid()
        left_b.fill.fore_color.rgb = c_pri
        left_b.line.fill.background()

        tb_thx = slide.shapes.add_textbox(Inches(1.2), Inches(1.85), Inches(10.8), Inches(1.2))
        self.add_mixed_runs(tb_thx.text_frame.paragraphs[0], title_zh, size_pt=28, bold=True, color=c_pri)

        tb_en = slide.shapes.add_textbox(Inches(1.2), Inches(2.85), Inches(10.8), Inches(0.55))
        self.add_mixed_runs(tb_en.text_frame.paragraphs[0], subtitle_en, size_pt=15, bold=False, color=c_sec)

        self.add_diagram_box(slide, 1.2, 3.85, 10.6, 1.45, fill_rgb=c_lgt, border_rgb=c_sec, line_w=1.2)
        self.add_box_text(slide, 1.45, 3.92, 10.1, 1.30, [
            (prompt_title, 12, True, c_pri),
            (prompt_body, 11.2, False, C_TEXT),
        ], align=PP_ALIGN.LEFT)

        tb_end = slide.shapes.add_textbox(Inches(1.2), Inches(5.85), Inches(10.8), Inches(0.65))
        self.add_mixed_runs(tb_end.text_frame.paragraphs[0], footer_text, size_pt=12.5, bold=False, color=C_MUTED)
        return slide

    def save(self, filename):
        self.prs.save(filename)
