"""全局参数、常量与默认文本基类。"""

from manim import TexTemplate, MathTex as _ManimMathTex, DEFAULT_STROKE_WIDTH
import numpy as np

mytemplate = TexTemplate()
mytemplate.add_to_preamble(r"\usepackage{ctex}").add_to_preamble(r"\setlength{\jot}{-5pt}")

RNG=np.random.default_rng(seed=3)

class MathTex(_ManimMathTex):
    """本包默认的 MathTex：多行文本居中对齐。

    与 manim 自带的 MathTex 完全兼容，仅将默认 TeX 环境由
    ``align*``（各行右对齐）改为 ``gather*``（各行居中）。
    需要其他对齐方式时可显式传入 ``tex_environment`` 覆盖，
    例如 ``tex_environment="align*"`` 恢复 manim 默认行为。
    """
    def __init__(self,*tex_strings,tex_environment="gather*",**kwargs):
        super().__init__(*tex_strings,tex_environment=tex_environment,**kwargs)

#PARAMETERS
#structures
bond_length=1
"""键长"""
bond_stroke_width=DEFAULT_STROKE_WIDTH
"""化学键线宽（默认取 manim 的 DEFAULT_STROKE_WIDTH，即 4）"""
edge=0.25
"""键边距"""
ratio_transition_state=1.2
"""过渡态键长比例"""
#open bond
openbond_length_ratio=0.5
"""开放价键（基团半键）默认直线长度（相对 length_global）"""
openbond_wave_span_ratio=0.8
"""开放价键末端波浪线的默认总长度（相对 length_global）"""
openbond_wave_amplitude_ratio=0.05
"""开放价键末端波浪线的默认振幅（相对 length_global）"""
openbond_wave_cycles=3.0
"""开放价键末端波浪线的默认周期数（总长 0.8 时波长为 0.8/3≈0.267，与旧默认 0.4/1.5 相同）"""
default_charge_edge=0.1
"""默认电荷边距"""
#reaction arrow
reaction_arrow_buffer=1
"""反应箭头长度相对上下方对象宽度较大值的默认余量"""
reaction_arrow_gap=0.2
"""反应箭头与上下方对象边界之间的默认间距"""
reaction_arrow_font_size=25
"""反应箭头上下方文本默认字号"""
#electron clouds
electron_cloud_length=bond_length
"""电子云单瓣卵形线长度"""
electron_cloud_width=0.55*bond_length
"""电子云单瓣卵形线宽度"""
electron_cloud_radius=0.5*bond_length
"""s轨道电子云半径"""
electron_cloud_small_ratio=0.5
"""杂化轨道小瓣与大瓣的尺寸比例"""
#texts
title_height=3
"""标题高度"""
title_coordinate=[0,title_height,0]
"""标题坐标"""
title_size=60
"""标题大小"""
subtitle_height=2.3
"""副标题高度"""
subtitle_coordinate=[0,subtitle_height,0]
"""副标题坐标"""
subtitle_size=30
"""副标题大小"""
description_height=-3
"""描述性文本高度"""
description_coordinate=[0,description_height,0]
"""描述性文本坐标"""
txt_size=35
"""文字大小"""
partial_charge_font_size=25
"""部分电荷字体大小"""
