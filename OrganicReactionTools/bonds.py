"""化学键类、开放价键 OpenBond、Bond 包装器、BondType 枚举与键查找器 BondLookup。"""

from manim import Polygon, VGroup, Line, DashedLine, VMobject
from manim.typing import Vector3D
import numpy as np
from enum import Enum

from .attributes import AttributeHolder
from .atoms import AtomicCluster
from .parameters import (openbond_length_ratio, openbond_wave_span_ratio,
                         openbond_wave_amplitude_ratio, openbond_wave_cycles)

#Mobject classes
class OutBond(Polygon):
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,attributes:'AttributeHolder'):

        start_point=start+start_edge*attributes.edge_global*np.array([np.cos(direction),np.sin(direction),0])
        end_point=start+(attributes.length_global-end_edge*attributes.edge_global)*np.array([np.cos(direction),np.sin(direction),0])
        
        vertices=[start_point,
                  end_point + attributes.base_ratio_outbond*(attributes.length_global-(start_edge+end_edge)*attributes.edge_global)/2 * np.array(
                      [-np.sin(direction), np.cos(direction), 0]),
                  end_point - attributes.base_ratio_outbond*(attributes.length_global-(start_edge+end_edge)*attributes.edge_global)/2 * np.array(
                      [-np.sin(direction), np.cos(direction), 0]),]

        super().__init__(
            *vertices,
            color=attributes.color,
            fill_opacity=1,
            stroke_width=0
        )

class InBond(VGroup):
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,attributes:'AttributeHolder'):
        
        start_point=start+start_edge*attributes.edge_global*np.array([np.cos(direction),np.sin(direction),0])
        end_point=start+(attributes.length_global-end_edge*attributes.edge_global)*np.array([np.cos(direction),np.sin(direction),0])
        end_point_1=end_point+attributes.base_ratio_inbond*(attributes.length_global-(start_edge+end_edge)*attributes.edge_global)/2*np.array(
            [-np.sin(direction),np.cos(direction),0])
        end_point_2=end_point-attributes.base_ratio_inbond*(attributes.length_global-(start_edge+end_edge)*attributes.edge_global)/2*np.array(
            [-np.sin(direction),np.cos(direction),0])

        num=attributes.num_inbond
        lines=[]
        for i in range(1,num+1):
            start_point_temp=end_point_1*i/num+start_point*(num-i)/num
            end_point_temp=end_point_2*i/num+start_point*(num-i)/num
            temp=Line(start=start_point_temp,end=end_point_temp,color=attributes.color,
                      stroke_width=attributes.bond_stroke_width/2)
            lines.append(temp)

        super().__init__(*lines)

class DashedBond(DashedLine):
    """过渡态虚键。

    length=None 时按旧约定绘制固定标称长度
    ``length_global*ratio_transition_state_dashedbond``（过渡态虚键比成键略长）；
    length 显式给定时按该长度精确绘制。经 Bond 包装器构造时
    会自动传入 start 与 end 的真实距离，使虚键画到指定端点。
    """
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,
                 attributes:'AttributeHolder',length:float|None=None):

        if length is None:
            length=attributes.length_global*attributes.ratio_transition_state_dashedbond
        start_point=start+np.array([np.cos(direction),np.sin(direction),0])*attributes.edge_global*start_edge
        end_point=start+np.array([np.cos(direction),np.sin(direction),0])*\
            (length-attributes.edge_global*end_edge)
        super().__init__(color=attributes.color,start=start_point,end=end_point,
                       stroke_width=attributes.bond_stroke_width,
                       dash_length=attributes.dashed_length_dashedbond,
                       dashed_ratio=attributes.dashed_ratio_dashedbond)

class NormalBond(Line):
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,attributes:'AttributeHolder'):

        start_point=start+np.array([np.cos(direction),np.sin(direction),0])*start_edge*attributes.edge_global
        end_point=start+np.array([np.cos(direction),np.sin(direction),0])*(attributes.length_global-end_edge*attributes.edge_global)
        super().__init__(start=start_point,end=end_point,color=attributes.color,
                         stroke_width=attributes.bond_stroke_width)

class DoubleBond(VGroup):
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,attributes:'AttributeHolder',
                 side:int=0,start_side_edge:bool=False,end_side_edge:bool=False):

        """
        手平行于屏幕平面，手掌心向屏幕内侧，食指从start指向end，大拇指的方向为较短的键的位置。
        side=0时：双键左右对称，两侧一样长。
        side=1时：右手确定较短的键的位置。
        side=-1时：左手确定较短的键的位置。
        side 缺省为 0（对称双线），两侧缩进缺省为 False。
        """

        if side not in (0,1,-1):
            raise ValueError(f"双键的 side 只能取 0、1、-1，实际为 {side}。")

        super().__init__(color=attributes.color)

        direction_vector=np.array([np.cos(direction),np.sin(direction),0])
        normal_vector=np.array([-np.sin(direction),np.cos(direction),0])
        end=start+direction_vector*attributes.length_global

        if side==0:

            start1=start+direction_vector*start_edge*attributes.edge_global+0.5*normal_vector*attributes.length_global*attributes.edge_ratio_double
            start2=start+direction_vector*start_edge*attributes.edge_global-0.5*normal_vector*attributes.length_global*attributes.edge_ratio_double
            end1=end-direction_vector*end_edge*attributes.edge_global+0.5*normal_vector*attributes.length_global*attributes.edge_ratio_double
            end2=end-direction_vector*end_edge*attributes.edge_global-0.5*normal_vector*attributes.length_global*attributes.edge_ratio_double

        elif side==1:

            start1=start+direction_vector*start_edge*attributes.edge_global
            end1=end-direction_vector*end_edge*attributes.edge_global
            start2=start+direction_vector*(start_edge*attributes.edge_global+start_side_edge*attributes.edge_ratio_double)\
                +normal_vector*attributes.length_global*attributes.distance_double
            end2=end-direction_vector*(end_edge*attributes.edge_global+end_side_edge*attributes.edge_ratio_double)\
                +normal_vector*attributes.length_global*attributes.distance_double

        elif side==-1:

            start1=start+direction_vector*start_edge*attributes.edge_global
            end1=end-direction_vector*end_edge*attributes.edge_global
            start2=start+direction_vector*(start_edge*attributes.edge_global+start_side_edge*attributes.edge_ratio_double)\
                -normal_vector*attributes.length_global*attributes.distance_double
            end2=end-direction_vector*(end_edge*attributes.edge_global+end_side_edge*attributes.edge_ratio_double)\
                -normal_vector*attributes.length_global*attributes.distance_double

        bond1=Line(start=start1,end=end1,color=attributes.color,stroke_width=attributes.bond_stroke_width)
        bond2=Line(start=start2,end=end2,color=attributes.color,stroke_width=attributes.bond_stroke_width)

        self.add(bond1,bond2)

class TripleBond(VGroup):
    def __init__(self,*,start:Vector3D,direction:float,start_edge=False,end_edge=False,attributes:'AttributeHolder'):

        super().__init__(color=attributes.color)

        direction_vector=np.array([np.cos(direction),np.sin(direction),0])
        normal_vector=np.array([-np.sin(direction),np.cos(direction),0])
        end=start+direction_vector*attributes.length_global

        start1=start+direction_vector*start_edge*attributes.edge_global
        end1=end-direction_vector*end_edge*attributes.edge_global
        bond1=Line(start=start1,end=end1,color=attributes.color,stroke_width=attributes.bond_stroke_width)

        start2=start+direction_vector*start_edge*attributes.edge_global-normal_vector*attributes.length_global*attributes.distance_triple
        end2=end-direction_vector*end_edge*attributes.edge_global-normal_vector*attributes.length_global*attributes.distance_triple
        bond2=Line(start=start2,end=end2,color=attributes.color,stroke_width=attributes.bond_stroke_width)

        start3=start+direction_vector*start_edge*attributes.edge_global+normal_vector*attributes.length_global*attributes.distance_triple
        end3=end-direction_vector*end_edge*attributes.edge_global+normal_vector*attributes.length_global*attributes.distance_triple
        bond3=Line(start=start3,end=end3,color=attributes.color,stroke_width=attributes.bond_stroke_width)

        self.add(bond1,bond2,bond3)

class OpenBond(VGroup):
    """开放价键（基团半键）：短直线段 + 开放端垂直于键的波浪线。

    单独展示基团、取代基或分子片段时，用它标明与其余分子的连接点，
    避免无文本标签的端点被误认为省略标签的碳原子。按 CDX 对外连接点
    约定（Atom_ExternalConnectionType 的 Wavy）：连接点由一条垂直于
    键端的波浪线表示，即直线段沿 direction 伸出 length，开放端位于
    直线段终点；波浪线以该点为中心、沿键的法向铺开，并沿键方向做
    正弦起伏。正弦相位取在 t=0.5 处过零，使直线终点正好落在波浪线
    的中心点上，半键不会从波浪线里穿出来。

    Parameters
    ----------
    start : Vector3D
        原子端锚点。
    direction : float
        从原子指向开放端的方向（弧度）。
    attributes : AttributeHolder
        样式属性（取 length_global、edge_global、bond_stroke_width、color）。
    length : float | None
        直线段可见长度；None 时取 length_global*openbond_length_ratio。
    start_edge : bool
        为 True 时直线起点从锚点沿 direction 缩进一个 edge_global
        （用于带文本标签的原子）。
    wave_span : float | None
        波浪线总长度（沿键的法向）；None 时取 length_global*openbond_wave_span_ratio。
    wave_amplitude : float | None
        波浪线振幅（沿键方向）；None 时取 length_global*openbond_wave_amplitude_ratio。
    wave_cycles : float | None
        波浪线周期数；None 时取 openbond_wave_cycles。

    Attributes
    ----------
    line : Line
        直线段。
    wave : VMobject
        波浪线。
    open_end : np.ndarray
        开放端坐标（直线终点、波浪线中点）。
    direction : float
        当前方向（弧度），指向开放端。
    """
    def __init__(self,*,
                 start:Vector3D,
                 direction:float,
                 attributes:'AttributeHolder',
                 length:float|None=None,
                 start_edge:bool=False,
                 wave_span:float|None=None,
                 wave_amplitude:float|None=None,
                 wave_cycles:float|None=None):
        super().__init__()
        self.attributes=attributes
        self.start_edge=start_edge
        self.length=attributes.length_global*openbond_length_ratio if length is None else length
        self.wave_span=attributes.length_global*openbond_wave_span_ratio if wave_span is None else wave_span
        self.wave_amplitude=attributes.length_global*openbond_wave_amplitude_ratio if wave_amplitude is None else wave_amplitude
        self.wave_cycles=openbond_wave_cycles if wave_cycles is None else wave_cycles
        if self.length<=0:
            raise ValueError(f"开放价键的长度必须大于 0，实际为 {self.length}。")
        if self.wave_span<=0:
            raise ValueError(f"开放价键波浪线的总长度必须大于 0，实际为 {self.wave_span}。")
        if self.wave_amplitude<=0:
            raise ValueError(f"开放价键波浪线的振幅必须大于 0，实际为 {self.wave_amplitude}。")
        if self.wave_cycles<=0:
            raise ValueError(f"开放价键波浪线的周期数必须大于 0，实际为 {self.wave_cycles}。")

        self.line=Line(start=[0,0,0],end=[1,0,0],color=attributes.color,
                       stroke_width=attributes.bond_stroke_width)
        self.wave=VMobject()
        self.wave.set_stroke(color=attributes.color,width=attributes.bond_stroke_width)
        self.add(self.line,self.wave)
        self.rebuild(start=start,direction=direction)

    def rebuild(self,*,start:Vector3D,direction:float)->None:
        """按新的原子锚点与方向原地重算直线段和波浪线（不删建对象）。"""
        self.start=np.array(start,dtype=float)
        self.direction=float(direction)
        direction_vector=np.array([np.cos(self.direction),np.sin(self.direction),0.0])
        normal_vector=np.array([-np.sin(self.direction),np.cos(self.direction),0.0])
        start_edge_offset=self.attributes.edge_global if self.start_edge else 0.0
        self.line_start=self.start+direction_vector*start_edge_offset
        self.open_end=self.line_start+direction_vector*self.length
        self.line.put_start_and_end_on(self.line_start,self.open_end)

        sample_count=max(24,int(np.ceil(self.wave_cycles*24)))
        t=np.linspace(0.0,1.0,sample_count+1)
        phase=2*np.pi*self.wave_cycles*(t-0.5)
        offsets=(normal_vector[None,:]*((t-0.5)*self.wave_span)[:,None]
                 +direction_vector[None,:]*(self.wave_amplitude*np.sin(phase))[:,None])
        self.wave.set_points_smoothly(self.open_end[None,:]+offsets)

class BondType(Enum):
    NORMAL_BOND=NormalBond
    IN_BOND=InBond
    OUT_BOND=OutBond
    DASHED_BOND=DashedBond
    DOUBLE_BOND=DoubleBond
    TRIPLE_BOND=TripleBond

class Bond(VGroup):
    def __init__(self,*,
                 bond_type:BondType,
                 start:AtomicCluster|Vector3D,
                 end:AtomicCluster|Vector3D,
                 start_edge=False,
                 end_edge=True,
                 attributes:AttributeHolder,
                 side:int|None=None,
                 start_side_edge:bool|None=None,
                 end_side_edge:bool|None=None,
                 atom1:str|None=None,
                 atom2:str|None=None):

        super().__init__(color=attributes.color)

        self.bond_type=bond_type
        self.start=start
        self.end=end
        if isinstance(start,AtomicCluster):
            self.start=start.atom_pos  # 键端点取原子锚点，不受 text_offset 影响
        if isinstance(end,AtomicCluster):
            self.end=end.atom_pos
        if bond_type==BondType.DOUBLE_BOND:
            # 双键的 side 与两侧缩进允许省略：省略时按对称双线、不额外缩进处理
            side=0 if side is None else side
            start_side_edge=bool(start_side_edge)
            end_side_edge=bool(end_side_edge)
        self.start_edge=start_edge
        self.end_edge=end_edge
        self.side=side
        self.start_side_edge=start_side_edge
        self.end_side_edge=end_side_edge
        self.atom1=atom1
        self.atom2=atom2
        angle_vector=self.end-self.start
        self.direction=np.arctan2(angle_vector[1],angle_vector[0])

        if bond_type==BondType.DOUBLE_BOND:
            bond=self.bond_type.value(start=self.start,direction=self.direction,
                                      start_edge=self.start_edge,end_edge=self.end_edge,
                                      attributes=attributes,
                                      side=side,start_side_edge=start_side_edge,end_side_edge=end_side_edge)
        elif bond_type==BondType.DASHED_BOND:
            # 虚键常用于超共轭等非标准长度的连接线，按 start 与 end 的真实距离绘制
            bond=self.bond_type.value(start=self.start,direction=self.direction,
                                      length=float(np.linalg.norm(angle_vector)),
                                      start_edge=self.start_edge,end_edge=self.end_edge,
                                      attributes=attributes)
        else:
            bond=self.bond_type.value(start=self.start,direction=self.direction,
                                      start_edge=self.start_edge,end_edge=self.end_edge,
                                      attributes=attributes)

        self.add(bond)


class BondLookup:
    """键查找器：查询 StructuralFormula 中原子之间的化学键。

    绑定到一个 StructuralFormula，所有查询都以其中的
    ``atomic_clusters[name][Bond]`` 键列表为唯一事实来源，
    键对象按身份比较。通常无需直接构造，可通过
    ``StructuralFormula.bond_lookup`` 属性访问。

    Parameters
    ----------
    sf : StructuralFormula
        被查询的结构式对象。
    """

    def __init__(self, sf: 'StructuralFormula'):
        self.sf = sf

    def _bonds_of(self, name: str) -> list[Bond]:
        if name not in self.sf.atomic_clusters:
            raise ValueError(f"原子 '{name}' 不存在于结构中。")
        return self.sf.atomic_clusters[name][Bond]

    def between(self, start: str, end: str) -> Bond:
        """返回两原子之间的键；若不存在则抛出 ValueError。"""
        bond = self.between_or_none(start, end)
        if bond is None:
            raise ValueError(f"原子 '{start}' 与 '{end}' 之间不存在键。")
        return bond

    def between_or_none(self, start: str, end: str) -> Bond | None:
        """返回两原子之间的键；若不存在则返回 None。"""
        if start == end:
            return None
        start_bonds = self._bonds_of(start)
        end_bonds = self._bonds_of(end)
        for bond in start_bonds:
            if bond in end_bonds:
                return bond
        return None

    def is_bonded(self, start: str, end: str) -> bool:
        """判断两原子之间是否存在键。"""
        return self.between_or_none(start, end) is not None

    def type_between(self, start: str, end: str) -> BondType:
        """返回两原子之间的键类型；若不存在则抛出 ValueError。"""
        return self.between(start, end).bond_type

    def bonds(self, name: str) -> list[Bond]:
        """返回某原子的全部键（副本列表）。"""
        return list(self._bonds_of(name))

    def of_type(self, name: str, bond_type: BondType) -> list[Bond]:
        """返回某原子指定类型的全部键。"""
        return [bond for bond in self._bonds_of(name) if bond.bond_type == bond_type]

    def find(self,
             start: str | None = None,
             end: str | None = None,
             bond_type: BondType | None = None) -> Bond | None:
        """按条件查找第一个匹配的键；找不到返回 None。

        start 与 end 至少提供其一（提供后分别要求键与该原子相连），
        bond_type 为可选的键类型过滤。
        """
        if start is None and end is None:
            raise ValueError("find 至少需要提供 start 或 end。")
        if start is not None:
            start_bonds = self._bonds_of(start)
        else:
            start_bonds = None
        if end is not None:
            end_bonds = self._bonds_of(end)
        else:
            end_bonds = None

        candidates = start_bonds if start_bonds is not None else end_bonds
        for bond in candidates:
            if start_bonds is not None and bond not in start_bonds:
                continue
            if end_bonds is not None and bond not in end_bonds:
                continue
            if bond_type is not None and bond.bond_type != bond_type:
                continue
            return bond
        return None

    def all_bonds(self) -> list[Bond]:
        """返回整个结构中去重后的全部键（按首次出现的顺序）。"""
        seen = set()
        result = []
        for data in self.sf.atomic_clusters.values():
            for bond in data[Bond]:
                if id(bond) not in seen:
                    seen.add(id(bond))
                    result.append(bond)
        return result
