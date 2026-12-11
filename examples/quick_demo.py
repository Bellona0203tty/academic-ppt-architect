"""
Minimal runnable example demonstrating AcademicDeckBuilder across three PUMC themes.
Run: python examples/quick_demo.py
"""
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scripts.ppt_base_engine import AcademicDeckBuilder, C_WHITE

def build_demo(theme_key="light_blue", out_name="demo_light_blue.pptx"):
    deck = AcademicDeckBuilder(
        theme_key=theme_key,
        sections=["1. 研究背景", "2. 方法设计", "3. 核心发现", "4. 政策启示"]
    )

    deck.add_cover_slide(
        top_tag="北京协和医学院卫生健康管理政策学院  |  学术汇报示例",
        title="基层卫生服务质量评价的方法学图谱与政策启示",
        subtitle="Methodological Landscape and Policy Implications of Primary Care Quality Assessment",
        meta_cards=[
            ("文献样本量", "N = 333 篇实证报告"),
            ("关联核验库", "2,268 条分析记录"),
            ("报告规范", "JBI & PRISMA-ScR")
        ],
        footer_text="汇报人：张彬婷   |   Academic PPT Architect v1.0"
    )

    s2 = deck.new_slide()
    deck.add_header(s2, 0, "多维功能体验视角弥补了传统临床指标的盲区", 2, 3)

    cx, cy = 3.6, 4.15
    for rad, fill_c, bdr_c in [
        (2.4, deck.theme["light"], deck.theme["secondary"]),
        (1.6, deck.theme["mid_bg"], deck.theme["primary"]),
        (0.85, deck.theme["primary"], C_WHITE),
    ]:
        oval = s2.shapes.add_shape(9, int(cx * 914400 - rad * 914400), int(cy * 914400 - rad * 914400), int(rad * 2 * 914400), int(rad * 2 * 914400))
        oval.fill.solid()
        oval.fill.fore_color.rgb = fill_c
        oval.line.color.rgb = bdr_c

    deck.add_box_text(s2, cx - 0.8, cy - 0.5, 1.6, 1.0, [("4 大核心属性", 11, True, C_WHITE)])
    deck.add_box_text(s2, cx - 1.2, cy - 1.48, 2.4, 0.45, [("3 大衍生属性", 10, True, deck.theme["primary"])])
    deck.add_box_text(s2, cx - 1.5, cy + 1.75, 3.0, 0.45, [("4 类评价视角谱系", 10, True, deck.theme["secondary"])])

    deck.add_card(s2, 6.6, 1.55, 6.1, 2.3, "1. 结构化视觉映射原则", [
        "涉及时间演进采用时间轴（Timeline）；多方对比采用热力图或雷达图。",
        "机制框架采用同心圆或层轴耦合图，拒绝干巴巴的方框堆砌。"
    ])
    deck.add_card(s2, 6.6, 4.15, 6.1, 2.3, "2. 排版与反 AI 味规范", [
        "中文严格使用微软雅黑，英文与数字严格使用 Times New Roman。",
        "右上角配备动态进度面包屑导航，剔除底部套路化总结框。"
    ], accent_color=deck.theme["secondary"])

    deck.add_closing_slide(
        title_zh="感谢聆听 · 敬请批评指正",
        subtitle_en="Thank You for Your Attention  |  Questions & Discussion",
        prompt_title="研讨问题（Discussion Prompt）：",
        prompt_body="如何将经过测量等值性验证的评估工具嵌入基层常态化绩效监测？",
        footer_text="北京协和医学院卫生健康管理政策学院   |   Academic PPT Architect"
    )

    deck.save(out_name)
    print(f"Generated {out_name}")

if __name__ == "__main__":
    build_demo("light_blue", "demo_light_blue.pptx")
