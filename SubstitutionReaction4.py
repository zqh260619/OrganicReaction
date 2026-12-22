#manim SubstitutionReaction4.py test -pqh --disable_caching

from OrganicReactionTools import *

class test(Scene):
    def construct(self):

        ShowText.sound_dir="audios/SubstitutionReaction4/"
        
        title=Title(text=r"\text{一些常见的取代反应的机理}\quad\text{补}",pos=ORIGIN)
        subtitle=Subtitle(text=r"\text{芳环上的取代反应}",pos=[0,-0.7,0])
        self.play(Write(title),Write(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title,subtitle))

        #descriptions
        text1=Description(text=r"\text{当我们需要把一个亲核的基团连到苯环上时，第一时间想到的应该是}\mathrm{S_NAr}")
        text2=Description(text=r"\text{可是在}\mathrm{S_NAr}\text{中，被取代的位点需要有一个可离去的基团}")
        text3=Description(text=r"\text{然而}\mathrm{H^-}\text{是一个极差的离去基团}")
        text4=Description(text=r"\text{因此}\mathrm{S_NAr}\text{面对没有离去基团的苯环时就会显得无能为力}")

        #SNAr反应式：亲核试剂Nu取代芳环上邻位于硝基的X，X以负离子形式离去
        #反应式整体缩到 0.8 倍，键线宽按同一比例调细
        scale_equation=0.8
        bond_width=3.2
        substrate=Benzene(center=ORIGIN,c_names=["C1","C2","C3","C4","C5","C6"],bond_stroke_width=bond_width)
        substrate.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        substrate.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.NORMAL_BOND,adjacency="N1")
        substrate.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        substrate.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        substrate.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        substrate.add_atom(name="X",direction=30*DEGREES,text=r"\mathrm{X}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C2")

        product=Benzene(center=ORIGIN,c_names=["C1","C2","C3","C4","C5","C6"],bond_stroke_width=bond_width)
        product.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                         bond_type=BondType.NORMAL_BOND,adjacency="C1")
        product.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                         bond_type=BondType.NORMAL_BOND,adjacency="N1")
        product.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                         bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        product.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        product.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        #Nu 是较宽的原子（团）符号，标签沿键方向外移，避免键与文字重合
        product.add_atom(name="Nu",direction=30*DEGREES,text=r"\mathrm{Nu}",
                         bond_type=BondType.NORMAL_BOND,adjacency="C2",
                         text_offset=0.15*np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0]))

        #左侧的Nu^-与右侧的X^-独立显示，负电荷都挂在右上角
        Nu_mob=AtomicCluster(text=r"\mathrm{Nu}",pos=ORIGIN,attributes=substrate.attributes)
        Nu_charge=Charge(charge_type=ChargeType.NEGATIVE,text=Nu_mob,pos=UR,attributes=substrate.attributes)
        Nu_negative=VGroup(Nu_mob,Nu_charge)
        X_mob=AtomicCluster(text=r"\mathrm{X}",pos=ORIGIN,attributes=substrate.attributes)
        X_charge=Charge(charge_type=ChargeType.NEGATIVE,text=X_mob,pos=UR,attributes=substrate.attributes)
        X_negative=VGroup(X_mob,X_charge)

        plus1=MathTex("+",font_size=txt_size)
        plus2=MathTex("+",font_size=txt_size)
        reaction_arrow=ReactionArrow(start=ORIGIN,above="",length=1.4,stroke_width=1.6)

        #横向排开：各对象只沿x平移，苯环中心与箭头始终在同一水平线上
        buff=0.35
        plus1.shift(RIGHT*(substrate.get_right()[0]+buff-plus1.get_left()[0]))
        Nu_negative.shift(RIGHT*(plus1.get_right()[0]+buff-Nu_negative.get_left()[0]))
        reaction_arrow.shift(RIGHT*(Nu_negative.get_right()[0]+buff-reaction_arrow.arrow.get_start()[0]))
        product.shift(RIGHT*(reaction_arrow.arrow.get_end()[0]+buff-product.get_left()[0]))
        plus2.shift(RIGHT*(product.get_right()[0]+buff-plus2.get_left()[0]))
        X_negative.shift(RIGHT*(plus2.get_right()[0]+buff-X_negative.get_left()[0]))
        #整组缩放，后面新建的 H 与红叉也按同一比例
        reaction_group=VGroup(substrate,plus1,Nu_negative,reaction_arrow,product,plus2,X_negative)
        reaction_group.scale(scale_equation)
        reaction_group.move_to(ORIGIN)

        self.play(FadeIn(reaction_group),ShowText(text_to=text1,sound="text1.mp3"),run_time=1.5)
        self.wait(5.65)

        #X变形为H：没有可离去的基团，产物一侧消失，同时在箭头中间打上红叉表示反应无法直接进行
        X_leaving_mob=substrate.atomic_clusters["X"][Mobject]
        H_mob=AtomicCluster(text=r"\mathrm{H}",pos=X_leaving_mob.get_center(),
                            attributes=substrate.attributes)
        H_mob.scale(scale_equation)
        cross_frame=Square(side_length=0.6*scale_equation).move_to(reaction_arrow.arrow.get_center())
        refusal_cross=Cross(cross_frame,stroke_color=RED,stroke_width=6)

        self.play(ReplacementTransform(X_leaving_mob,H_mob),
                  FadeOut(product,plus2,X_negative),
                  Create(refusal_cross),
                  ShowText(text_from=text1,text_to=text2,sound="text2.mp3"),
                  run_time=1.5)
        self.wait(4.59)
        self.play(ShowText(text_from=text2,text_to=text3,sound="text3.mp3"))
        #H 闪一下：闪到中间时变红并放大，提示这个 H 是极差的离去基团
        self.play(H_mob.animate.set_color(RED).scale(1.5),rate_func=there_and_back,run_time=1.5)
        self.wait(1.15)
        self.play(ShowText(text_from=text3,text_to=text4,sound="text4.mp3"))
        self.wait(5.31)

        substrate.remove(X_leaving_mob)
        substrate.atomic_clusters["X"][Mobject]=H_mob
        substrate.add(H_mob)

        reaction_group.remove(product,plus2,X_negative)

        #反应式与红叉一起退出
        self.play(FadeOut(reaction_group,refusal_cross,text4),run_time=1)
        self.wait(0.5)

        #-----------------------VNS mechanism-----------------------

        #descriptions
        text5=Description(text=r"\text{但是在1978年，J.Goli\'nski和M.Makosza发现}")
        text6=Description(text=r"\text{在碱性条件下，}\mathrm{ClCH_2SO_2Ph}\text{可以在硝基芳香化合物的邻位或对位取代氢原子}")
        text7=Description(text=r"\text{形成苯基砜甲基取代产物}")
        text8=Description(text=r"\text{进一步的实验表明，在邻位或者对位卤代的硝基苯中}")
        text9=Description(text=r"\mathrm{H}\text{被取代的反应速率快于卤素原子被取代}")
        text10=Description(text=r"\text{这个反应的机理就是}\mathrm{VNS}\text{机理}")
        text11=Description(text=r"\mathrm{VNS}\text{机理，全称}\mathrm{Vicarious\ Nucleophilic\ Substitution}")
        text12=Description(text=r"\text{翻译为中文就是间接亲核取代反应}")
        text13=Description(text=r"\text{意思就是底物中的}\mathrm{H}\text{不是被直接取代的，而是通过一种间接的方式离去}")

        #VNS反应式：硝基苯与氯甲基苯基砜在KOH/DMSO中反应，再经酸处理，生成苯基砜甲基在硝基邻位、对位的两种产物
        #两个箭头要等长、且长度要盖过上方较宽的氯甲基苯基砜，整式因此更宽，第二式再缩一点；键线宽按同一比例收，观感与第一式一致
        scale_vns=0.72
        bond_width_vns=bond_width*scale_vns/scale_equation
        substrate_vns=Benzene(center=ORIGIN,c_names=["C1","C2","C3","C4","C5","C6"],bond_stroke_width=bond_width_vns)
        substrate_vns.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                               bond_type=BondType.NORMAL_BOND,adjacency="C1")
        substrate_vns.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                               bond_type=BondType.NORMAL_BOND,adjacency="N1")
        substrate_vns.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                               bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        substrate_vns.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        substrate_vns.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)

        #第一个箭头上方：氯甲基苯基砜，中心C无文本标签，左下30°连Cl、右下30°连S，S的右上60°/左下60°为双键O、右下30°为Ph
        sulfone_vns=StructuralFormula(name="C1",pos=ORIGIN,text=None,bond_stroke_width=bond_width_vns)
        sulfone_vns.add_atom(name="Cl1",direction=210*DEGREES,text=r"\mathrm{Cl}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        sulfone_vns.add_atom(name="S1",direction=330*DEGREES,text=r"\mathrm{S}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        sulfone_vns.add_atom(name="O1",direction=60*DEGREES,text=r"\mathrm{O}",
                             bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        sulfone_vns.add_atom(name="O2",direction=240*DEGREES,text=r"\mathrm{O}",
                             bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        #Ph 是较宽的原子（团）符号，标签沿键方向外移，避免键与文字重合
        sulfone_vns.add_atom(name="Ph1",direction=330*DEGREES,text=r"\mathrm{Ph}",
                             bond_type=BondType.NORMAL_BOND,adjacency="S1",
                             text_offset=0.15*np.array([np.cos(330*DEGREES),np.sin(330*DEGREES),0]))

        #两个箭头等长（长度盖过上方较宽的氯甲基苯基砜）：第一个下方KOH/DMSO，第二个上方H3O+
        #箭头上下方的条件文字比默认字号大一号（整式缩到 0.72 后仍清楚）
        arrow_font_size=32
        arrow_length=sulfone_vns.width+0.1
        arrow1_vns=ReactionArrow(start=ORIGIN,above=sulfone_vns,below=r"\mathrm{KOH/DMSO}",length=arrow_length,
                                 font_size=arrow_font_size)
        arrow2_vns=ReactionArrow(start=ORIGIN,above=r"\mathrm{H_3O^+}",length=arrow_length,font_size=arrow_font_size)

        #SO2Ph 标签整体右移，使键正对首字符S的中心，而不是整段文字的中心
        SO2Ph_label=MathTex(r"\mathrm{SO_2Ph}",font_size=substrate_vns.attributes.font_size,tex_template=mytemplate)
        SO2Ph_first=MathTex(r"\mathrm{S}",font_size=substrate_vns.attributes.font_size,tex_template=mytemplate)
        SO2Ph_offset=RIGHT*(SO2Ph_label.width/2-SO2Ph_first.width/2)

        #产物一：苯基砜甲基在硝基邻位（C2），SO2Ph朝右下30°连出
        product_ortho_vns=Benzene(center=ORIGIN,c_names=["C1","C2","C3","C4","C5","C6"],bond_stroke_width=bond_width_vns)
        product_ortho_vns.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                                   bond_type=BondType.NORMAL_BOND,adjacency="C1")
        product_ortho_vns.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                                   bond_type=BondType.NORMAL_BOND,adjacency="N1")
        product_ortho_vns.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                                   bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        product_ortho_vns.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        product_ortho_vns.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        product_ortho_vns.add_atom(name="CH2",direction=30*DEGREES,text=None,
                                   bond_type=BondType.NORMAL_BOND,adjacency="C2")
        product_ortho_vns.add_atom(name="SO2Ph",direction=330*DEGREES,text=r"\mathrm{SO_2Ph}",
                                   bond_type=BondType.NORMAL_BOND,adjacency="CH2",
                                   text_offset=SO2Ph_offset)

        #产物二：苯基砜甲基在硝基对位（C4）
        product_para_vns=Benzene(center=ORIGIN,c_names=["C1","C2","C3","C4","C5","C6"],bond_stroke_width=bond_width_vns)
        product_para_vns.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="C1")
        product_para_vns.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="N1")
        product_para_vns.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                                  bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        product_para_vns.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        product_para_vns.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        product_para_vns.add_atom(name="CH2",direction=270*DEGREES,text=None,
                                  bond_type=BondType.NORMAL_BOND,adjacency="C4")
        product_para_vns.add_atom(name="SO2Ph",direction=330*DEGREES,text=r"\mathrm{SO_2Ph}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="CH2",
                                  text_offset=SO2Ph_offset)

        plus_vns=MathTex("+",font_size=txt_size)

        #横向排开：各对象只沿x平移，苯环中心与箭头始终在同一水平线上；两种产物之间用加号连接
        buff=0.3
        substrate_vns.shift(RIGHT*(-5.0))
        arrow1_vns.shift(RIGHT*(substrate_vns.get_right()[0]+buff-arrow1_vns.get_left()[0]))
        arrow2_vns.shift(RIGHT*(arrow1_vns.get_right()[0]+buff-arrow2_vns.get_left()[0]))
        product_ortho_vns.shift(RIGHT*(arrow2_vns.get_right()[0]+buff-product_ortho_vns.get_left()[0]))
        plus_vns.shift(RIGHT*(product_ortho_vns.get_right()[0]+buff-plus_vns.get_left()[0]))
        product_para_vns.shift(RIGHT*(plus_vns.get_right()[0]+buff-product_para_vns.get_left()[0]))
        reaction_group_vns=VGroup(substrate_vns,arrow1_vns,arrow2_vns,
                                  product_ortho_vns,plus_vns,product_para_vns)
        reaction_group_vns.scale(scale_vns)
        reaction_group_vns.move_to(ORIGIN)

        self.play(FadeIn(reaction_group_vns),ShowText(text_to=text5,sound="text5.mp3"),run_time=1.5)
        self.wait(3.13)
        self.play(ShowText(text_from=text5,text_to=text6,sound="text6.mp3"))
        self.wait(5.86)
        self.play(ShowText(text_from=text6,text_to=text7,sound="text7.mp3"))
        self.wait(1.93)
        self.play(ShowText(text_from=text7,text_to=text8,sound="text8.mp3"))
        self.wait(3.44)
        self.play(ShowText(text_from=text8,text_to=text9,sound="text9.mp3"))
        self.wait(2.77)

        #标题用三个独立字母拼成，坐标写死（由 test.py 的 TestVNSExpand 标定：总宽与整体排版的 VNS 一致）
        VNS_mechanism=VGroup(MathTex(r"\mathrm{V}",font_size=title_size,tex_template=mytemplate),
                             MathTex(r"\mathrm{N}",font_size=title_size,tex_template=mytemplate),
                             MathTex(r"\mathrm{S}",font_size=title_size,tex_template=mytemplate))
        VNS_mechanism[0].move_to([-0.4164,3.0,0])
        VNS_mechanism[1].move_to([0.0879,3.0,0])
        VNS_mechanism[2].move_to([0.5043,3.0,0])
        V_letter,N_letter,S_letter=VNS_mechanism
        self.play(ShowText(text_from=text9,text_to=text10,sound="text10.mp3"))
        self.play(Write(VNS_mechanism))
        self.wait(2.12)

        #反应式淡出，标题保留
        self.play(FadeOut(reaction_group_vns),run_time=1)
        self.wait(0.5)

        #VNS拆成三个字母，移到画面纵向中心，再分别扩展成三个单词（坐标写死，由 test.py 的 TestVNSExpand 标定）
        words=VGroup(MathTex(r"\mathrm{V}",r"\mathrm{icarious}",arg_separator="",font_size=title_size,tex_template=mytemplate),
                     MathTex(r"\mathrm{N}",r"\mathrm{ucleophilic}",arg_separator="",font_size=title_size,tex_template=mytemplate),
                     MathTex(r"\mathrm{S}",r"\mathrm{ubstitution}",arg_separator="",font_size=title_size,tex_template=mytemplate))
        words[0].move_to([-3.4697,0,0])
        words[1].move_to([-0.1384,-0.0673,0])
        words[2].move_to([3.6081,0.0072,0])

        #三个字母移到各词首字母的位置（词距 0.263、基线 -0.2313）
        self.play(V_letter.animate.move_to([-4.566,0,0]),
                  N_letter.animate.move_to([-1.653,-0.0072,0]),
                  S_letter.animate.move_to([2.0085,0.0072,0]),
                  ShowText(text_from=text10,text_to=text11,sound="text11.mp3"),
                  run_time=1.5)
        self.wait(0.5)

        self.play(Write(words[0][1]),Write(words[1][1]),Write(words[2][1]),run_time=1.5)
        self.wait(1.49)
        self.play(ShowText(text_from=text11,text_to=text12,sound="text12.mp3"))
        self.wait(2.48)
        self.play(ShowText(text_from=text12,text_to=text13,sound="text13.mp3"))
        self.wait(5.18)

        #三个字母飞回标题位置（画面只保留 VNS），其余字母同时淡出
        self.play(V_letter.animate.move_to([-0.4164,3.0,0]),
                  N_letter.animate.move_to([0.0879,3.0,0]),
                  S_letter.animate.move_to([0.5043,3.0,0]),
                  FadeOut(words[0][1]),FadeOut(words[1][1]),FadeOut(words[2][1]),FadeOut(text13),
                  run_time=1.5)
        self.wait(1.5)

        #descriptions
        text14=Description(text=r"\text{首先体系中的碱夺取}\mathrm{ClCH_2SO_2Ph}\text{的酸性}\mathrm{\alpha-H}\text{，形成碳负离子}")
        text15=Description(text=r"\text{然后这个碳负离子进攻苯环上硝基的邻位或者对位（此处以邻位为例）}")
        text16=Description(text=r"\text{形成}\mathrm{\sigma-}\text{络合物}")
        text17=Description(text=r"\text{接着发生}\mathrm{\beta-}\text{消除，生成一分子的}\mathrm{HCl}\text{，环恢复芳香性}")
        text18=Description(text=r"\text{最后将体系酸化，碳负离子被质子化，得到产物}")

        #氯甲基苯基砜：中心 C 带标签（便于楔形键收在字母边缘），左上150°、正下方270° 各连一个 H，右下330° 连 Cl，右上30° 连 SO2Ph
        sulfone_mob=StructuralFormula(name="C1",pos=ORIGIN,text=r"\mathrm{C}")
        sulfone_mob.add_atom(name="H1",direction=150*DEGREES,text=r"\mathrm{H}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        sulfone_mob.add_atom(name="H2",direction=270*DEGREES,text=r"\mathrm{H}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        sulfone_mob.add_atom(name="Cl1",direction=330*DEGREES,text=r"\mathrm{Cl}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        #SO2Ph 标签沿用产物里的位移，让键正对首字符 S 的中心
        sulfone_mob.add_atom(name="S1",direction=30*DEGREES,text=r"\mathrm{SO_2Ph}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=SO2Ph_offset)

        self.play(Create(sulfone_mob),run_time=1.5)
        self.wait(2)

        #左上角 H 的左侧显示 HO-（负电荷在 O 的右上）
        H1_pos=sulfone_mob.atomic_clusters["H1"]["pos"]
        HO_pos=H1_pos+np.array([-sulfone_mob.attributes.length_global,0,0])
        #HO 标签整体左移：键要正对右侧 O 的中心，而不是整段文字的中心
        HO_label=MathTex(r"\mathrm{HO}",font_size=sulfone_mob.attributes.font_size,tex_template=mytemplate)
        HO_oxygen=MathTex(r"\mathrm{O}",font_size=sulfone_mob.attributes.font_size,tex_template=mytemplate)
        HO_offset=LEFT*(HO_label.width/2-HO_oxygen.width/2)
        HO_mob=AtomicCluster(text=r"\mathrm{HO}",pos=HO_pos,text_offset=HO_offset,attributes=sulfone_mob.attributes)
        sulfone_mob.register_atom(name="HO",mobject=HO_mob)
        sulfone_mob.add_charge(text="HO",pos=UR,charge_type=ChargeType.NEGATIVE)
        HO_negative=sulfone_mob.charges["HO"]

        self.add(HO_mob,HO_negative)
        self.play(FadeIn(HO_mob),FadeIn(HO_negative),run_time=0.8)
        self.wait(0.5)
        self.play(ShowText(text_to=text14,sound="text14.mp3"))

        #负电荷进攻H：O-H成键、C-H键断裂并在C上留下负电荷（碳负离子）
        C1_H1_bond=sulfone_mob.bond_lookup.between("C1","H1")
        HO_H1_bond=sulfone_mob.build_bond(start="HO",end="H1",bond_type=BondType.NORMAL_BOND)
        C1_negative=sulfone_mob.build_charge(text="C1",pos=DL,charge_type=ChargeType.NEGATIVE)

        step_ho_attack=ElectronMigrationStep(
            replace=[(HO_negative,HO_H1_bond),
                     (C1_H1_bond,C1_negative)],
        )
        self.play(sulfone_mob.electron_migration(steps=[step_ho_attack],run_time=1.5))
        self.wait(0.5)

        #生成H2O：HO-与那个H合并成一个水分子（碳负离子留在原处）
        H1_mob=sulfone_mob.atomic_clusters["H1"][Mobject]
        H2O_mob=AtomicCluster(text=r"\mathrm{H_2O}",pos=HO_pos+np.array([0.1,0.35,0]),attributes=sulfone_mob.attributes)
        self.play(ReplacementTransform(VGroup(HO_mob,H1_mob,HO_H1_bond),H2O_mob),run_time=1.5)
        sulfone_mob.remove(HO_mob,H1_mob,HO_H1_bond)
        self.wait(1)

        #H2O 消失，碳负离子右移让出位置
        self.play(FadeOut(H2O_mob),run_time=1)
        sulfone_mob.remove(H2O_mob)
        self.wait(0.5)
        self.play(sulfone_mob.animate.shift(RIGHT*1.0),run_time=1.5)
        for atom_vns in sulfone_mob.atomic_clusters.values():
            atom_vns["pos"]=np.array(atom_vns["pos"])+RIGHT*1.0
        self.wait(0.5)

        #硝基苯：硝基在正上方（C1 正上方 90°），硝基右侧的邻位 C2 上显示一个 H
        nitrobenzene_mob=Benzene(center=np.array([-1.9,-0.4,0]),c_names=["C1","C2","C3","C4","C5","C6"])
        nitrobenzene_mob.add_atom(name="N1",direction=90*DEGREES,text=r"\mathrm{N}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="C1")
        nitrobenzene_mob.add_atom(name="O1",direction=150*DEGREES,text=r"\mathrm{O}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="N1")
        nitrobenzene_mob.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                                  bond_type=BondType.DOUBLE_BOND,adjacency="N1",side=0)
        nitrobenzene_mob.add_charge(text="N1",pos=LEFT,charge_type=ChargeType.POSITIVE)
        nitrobenzene_mob.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        nitrobenzene_mob.add_atom(name="H1",direction=30*DEGREES,text=r"\mathrm{H}",
                                  bond_type=BondType.NORMAL_BOND,adjacency="C2")

        self.play(Create(nitrobenzene_mob),ShowText(text_from=text14,text_to=text15,sound="text15.mp3"),run_time=2.5)
        self.play(sulfone_mob.rotate_atoms(atom_names=["C1","H2","Cl1","S1"],center="C1",
                                           angle=30*DEGREES,run_time=1.5))
        self.wait(0.5)

        #碳负离子进攻苯环：先让两只分子就位——碳负离子的碳 C1 落在硝基苯 C2 的正右侧、相距一个键长
        nitro_shift=RIGHT*0.58
        C1_live=np.array(sulfone_mob.atomic_clusters["C1"][Mobject].get_center())
        C2_pos=np.array(nitrobenzene_mob.atomic_clusters["C2"]["pos"])+nitro_shift
        C1_target=C2_pos+RIGHT

        attack_shift=C1_target-C1_live
        self.play(nitrobenzene_mob.animate.shift(nitro_shift),
                  sulfone_mob.animate.shift(attack_shift),run_time=1.5)
        for atom_vns in sulfone_mob.atomic_clusters.values():
            atom_vns["pos"]=np.array(atom_vns["pos"])+attack_shift
        for atom_vns in nitrobenzene_mob.atomic_clusters.values():
            atom_vns["pos"]=np.array(atom_vns["pos"])+nitro_shift

        #这一连串电子转移放在同一个转移动画里：
        #负电荷 → C-C 键（OutBond，朝向观察者）；环右上双键 → C-N 变双键；N=O 双键 → O 上变成负电荷；
        #同时苯环上的 C-H 逆时针转 15°（30°→45°）并变成 InBond（背离观察者）
        #end_edge=True：楔形粗端停在 C 标签边缘，两个角不会顶在键的交点上
        cc_bond=OutBond(start=C2_pos,direction=0*DEGREES,
                        start_edge=False,end_edge=True,attributes=sulfone_mob.attributes)

        ring_H1_bond=nitrobenzene_mob.bond_lookup.between("C2","H1")
        ring_H1_mob=nitrobenzene_mob.atomic_clusters["H1"][Mobject]
        ring_H1_target=C2_pos+np.array([np.cos(45*DEGREES),np.sin(45*DEGREES),0])
        nitrobenzene_mob.atomic_clusters["H1"]["pos"]=ring_H1_target
        ring_H1_bond_in=nitrobenzene_mob.build_bond(start="C2",end="H1",bond_type=BondType.IN_BOND)
        ring_H1_mob_new=ring_H1_mob.copy().move_to(ring_H1_target)

        C1_C2_double=nitrobenzene_mob.bond_lookup.between("C1","C2")
        C1_N1_single=nitrobenzene_mob.bond_lookup.between("C1","N1")
        N1_O2_double=nitrobenzene_mob.bond_lookup.between("N1","O2")

        C1_C2_single=nitrobenzene_mob.build_bond(start="C1",end="C2",bond_type=BondType.NORMAL_BOND)
        C1_N1_double=nitrobenzene_mob.build_bond(start="C1",end="N1",bond_type=BondType.DOUBLE_BOND,side=0)
        N1_O2_single=nitrobenzene_mob.build_bond(start="N1",end="O2",bond_type=BondType.NORMAL_BOND)
        O2_negative=nitrobenzene_mob.build_charge(text="O2",pos=UR,charge_type=ChargeType.NEGATIVE)

        #C-H 逆时针转 15°（30°→45°）并变成 InBond：作为一个独立动画与电子转移同时开始（不塞进 electron_migration）。
        step_attack=ElectronMigrationStep(
            replace=[(C1_negative,cc_bond),
                     BondLinePair(source=VGroup(C1_C2_double,C1_N1_single),
                                  target=VGroup(C1_C2_single,C1_N1_double)),
                     (N1_O2_double,VGroup(N1_O2_single,O2_negative))],
        )
        ring_H1_turn=AnimationGroup(ReplacementTransform(ring_H1_bond,ring_H1_bond_in,run_time=1),
                                    ReplacementTransform(ring_H1_mob,ring_H1_mob_new,run_time=1),
                                    lag_ratio=0)
        attack_migration=nitrobenzene_mob.electron_migration(steps=[step_attack],run_time=2.0)
        self.play(attack_migration,
                  Succession(ring_H1_turn,Wait(attack_migration.run_time-1)),
                  ShowText(text_from=text15,text_to=text16,sound="text16.mp3"))
        sulfone_mob.remove(C1_negative)
        nitrobenzene_mob.atomic_clusters["C2"][Bond].remove(ring_H1_bond)
        nitrobenzene_mob.atomic_clusters["H1"][Bond].remove(ring_H1_bond)
        nitrobenzene_mob.register_bond(start="C2",end="H1",bond=ring_H1_bond_in)
        nitrobenzene_mob.atomic_clusters["H1"][Mobject]=ring_H1_mob_new
        self.wait(2)

        #消除 HCl：先在苯环上 H 的正上方显示 OH-（负电荷在 O 的左上）
        ring_H1_pos=np.array(nitrobenzene_mob.atomic_clusters["H1"]["pos"])
        OH_pos=ring_H1_pos+UP*1.0
        #OH 标签整体右移，让键正对左侧 O 的中心
        OH_label=MathTex(r"\mathrm{OH}",font_size=nitrobenzene_mob.attributes.font_size,tex_template=mytemplate)
        OH_oxygen=MathTex(r"\mathrm{O}",font_size=nitrobenzene_mob.attributes.font_size,tex_template=mytemplate)
        OH_offset=RIGHT*(OH_label.width/2-OH_oxygen.width/2)
        OH_mob=AtomicCluster(text=r"\mathrm{OH}",pos=OH_pos,text_offset=OH_offset,
                             attributes=nitrobenzene_mob.attributes)
        nitrobenzene_mob.register_atom(name="OH",mobject=OH_mob)
        nitrobenzene_mob.add_charge(text="OH",pos=UL,charge_type=ChargeType.NEGATIVE)
        OH_negative=nitrobenzene_mob.charges["OH"]

        self.add(OH_mob,OH_negative)
        self.play(FadeIn(OH_mob),FadeIn(OH_negative),run_time=0.8)
        self.play(ShowText(text_from=text16,text_to=text17,sound="text17.mp3"))

        #OH- 的负电荷变成 H-OH 键；环上 C-H 与 C-C 楔形键变成 C=C（side=0）；C-Cl 的电子给 Cl（右上负电荷）
        C2_H1_bond=nitrobenzene_mob.bond_lookup.between("C2","H1")
        C1_Cl1_bond=sulfone_mob.bond_lookup.between("C1","Cl1")
        H_OH_bond=nitrobenzene_mob.build_bond(start="H1",end="OH",bond_type=BondType.NORMAL_BOND)
        C2_C1_double=DoubleBond(start=C2_pos,direction=0*DEGREES,start_edge=False,end_edge=True,
                                attributes=nitrobenzene_mob.attributes,side=0)
        Cl1_negative=sulfone_mob.build_charge(text="Cl1",pos=UR,charge_type=ChargeType.NEGATIVE)

        step_elimination=ElectronMigrationStep(
            replace=[(OH_negative,H_OH_bond),
                     (VGroup(C2_H1_bond,cc_bond),C2_C1_double),
                     (C1_Cl1_bond,Cl1_negative)],
        )
        self.play(nitrobenzene_mob.electron_migration(steps=[step_elimination],run_time=1.5))
        sulfone_mob.atomic_clusters["C1"][Bond].remove(C1_Cl1_bond)
        sulfone_mob.atomic_clusters["Cl1"][Bond].remove(C1_Cl1_bond)
        sulfone_mob.register_charge(name="Cl1",charge=Cl1_negative)
        sulfone_mob.remove(C1_Cl1_bond)
        for line_vns in C2_C1_double.submobjects:
            nitrobenzene_mob.remove(line_vns)
        nitrobenzene_mob.remove(ring_H1_bond,ring_H1_mob)

        #H-OH 与 Cl- 离开
        ring_H1_mob=nitrobenzene_mob.atomic_clusters["H1"][Mobject]
        Cl1_mob=sulfone_mob.atomic_clusters["Cl1"][Mobject]
        self.play(FadeOut(OH_mob,H_OH_bond,ring_H1_mob,Cl1_mob,Cl1_negative),run_time=1)
        nitrobenzene_mob.remove(OH_mob,H_OH_bond,ring_H1_mob,Cl1_negative)
        sulfone_mob.remove(Cl1_mob)

        #连出去的那个 C=C 及其外侧的对象（碳负离子的碳、H、SO2Ph）一起绕苯环右上角的 C 逆时针转 30°
        self.play(sulfone_mob.rotate_atoms(atom_names=["C1","H2","S1"],center=C2_pos,
                                          angle=30*DEGREES,run_time=1.5),
                  Rotate(C2_C1_double,angle=30*DEGREES,about_point=C2_pos,run_time=1.5))
        self.wait(1.5)

        #恢复芳香性：右侧 O 的负电荷 + N-O 键 → N=O；C=N 与环上 C-C → C-N 与环上 C=C；
        #环外 C=C → 环外 C-C + 环外 C 上的负电荷
        sulfone_mob.charges.pop("C1",None)
        sulfone_mob.charges.pop("Cl1",None)

        N1_O2_single=nitrobenzene_mob.bond_lookup.between("N1","O2")
        O2_negative=nitrobenzene_mob.charges["O2"]
        N1_O2_double=nitrobenzene_mob.build_bond(start="N1",end="O2",bond_type=BondType.DOUBLE_BOND,side=0)

        C1_N1_double=nitrobenzene_mob.bond_lookup.between("C1","N1")
        C1_N1_single=nitrobenzene_mob.build_bond(start="C1",end="N1",bond_type=BondType.NORMAL_BOND)

        C1_C2_single=nitrobenzene_mob.bond_lookup.between("C1","C2")
        C1_C2_double=nitrobenzene_mob.build_bond(start="C1",end="C2",bond_type=BondType.DOUBLE_BOND,side=-1,
                                                 start_side_edge=True,end_side_edge=True)

        C2_C1_single=NormalBond(start=C2_pos,direction=30*DEGREES,start_edge=False,end_edge=True,
                                attributes=nitrobenzene_mob.attributes)
        C1_sub_negative=sulfone_mob.build_charge(text="C1",pos=RIGHT,charge_type=ChargeType.NEGATIVE)

        #C=N 与环 C-C 是键级整体互换，用 BondLinePair 把两侧的键拆成线段按最小位移配对：
        #C=N 靠 C2 一侧的 π 线自己走过去、成为环 C=C 的内侧短线，两条 σ 线原地不动。
        step_rearomatization=ElectronMigrationStep(
            replace=[(VGroup(N1_O2_single,O2_negative),N1_O2_double),
                     BondLinePair(source=VGroup(C1_N1_double,C1_C2_single),
                                  target=VGroup(C1_N1_single,C1_C2_double)),
                     (C2_C1_double,VGroup(C2_C1_single,C1_sub_negative))],
        )
        self.play(nitrobenzene_mob.electron_migration(steps=[step_rearomatization],run_time=2.0))
        sulfone_mob.register_charge(name="C1",charge=C1_sub_negative)
        nitrobenzene_mob.remove(C1_sub_negative,C2_C1_single)
        nitrobenzene_mob.charges.pop("C1",None)
        self.wait(1)

        #酸化：碳负离子右下出现 H-OH2+，左侧的 H 在 C 的右下 60°（H3O+ 的 H 就是待转移的那个质子）
        C1_pos=np.array(sulfone_mob.atomic_clusters["C1"]["pos"])
        acid_direction=np.array([np.cos(300*DEGREES),np.sin(300*DEGREES),0])
        H3O_H_pos=C1_pos+acid_direction*sulfone_mob.attributes.length_global
        H3O_O_pos=H3O_H_pos+acid_direction*sulfone_mob.attributes.length_global
        H3O_H_mob=AtomicCluster(text=r"\mathrm{H}",pos=H3O_H_pos,attributes=sulfone_mob.attributes)
        #OH_2 标签整体右移：H-O 键要正对左侧 O 的中心，而不是整段文字的中心
        H3O_O_label=MathTex(r"\mathrm{OH_2}",font_size=sulfone_mob.attributes.font_size,tex_template=mytemplate)
        H3O_O_char=MathTex(r"\mathrm{O}",font_size=sulfone_mob.attributes.font_size,tex_template=mytemplate)
        H3O_O_offset=RIGHT*(H3O_O_label.width/2-H3O_O_char.width/2)
        H3O_O_mob=AtomicCluster(text=r"\mathrm{OH_2}",pos=H3O_O_pos,text_offset=H3O_O_offset,
                                attributes=sulfone_mob.attributes)
        sulfone_mob.register_atom(name="H3",mobject=H3O_H_mob)
        sulfone_mob.register_atom(name="O3",mobject=H3O_O_mob)
        H3O_bond=sulfone_mob.build_bond(start="H3",end="O3",bond_type=BondType.NORMAL_BOND)
        #正电荷放在 OH_2 的左下：左上被进键的 H-O 键占住，正左方要留给 H-O 键断裂后生成的孤对电子
        sulfone_mob.add_charge(text="O3",pos=DL,charge_type=ChargeType.POSITIVE)
        H3O_positive=sulfone_mob.charges["O3"]

        self.add(H3O_H_mob,H3O_O_mob,H3O_bond,H3O_positive)
        self.play(FadeIn(H3O_H_mob),FadeIn(H3O_O_mob),FadeIn(H3O_bond),FadeIn(H3O_positive),
                  ShowText(text_from=text17,text_to=text18,sound="text18.mp3"),
                  run_time=1)

        #负电荷变成 C-H 键；H-O 键的电子变成 O 左侧的孤对电子，正电荷同时消失
        C1_H3_bond=sulfone_mob.build_bond(start="C1",end="H3",bond_type=BondType.NORMAL_BOND)
        H3O_lone_pair=sulfone_mob.build_charge(text="O3",pos=LEFT,charge_type=ChargeType.PAIR)
        step_acidification=ElectronMigrationStep(
            replace=[(C1_sub_negative,C1_H3_bond),
                     (H3O_bond,H3O_lone_pair)],
            fadeout=[H3O_positive],
        )
        self.play(sulfone_mob.electron_migration(steps=[step_acidification],run_time=1.5))

        #剩下的水（OH_2，连同 O 上的孤对电子）退场
        self.play(FadeOut(H3O_O_mob,H3O_lone_pair),run_time=1)
        sulfone_mob.remove(H3O_O_mob,H3O_lone_pair)
        sulfone_mob.charges.pop("O3",None)
        self.wait(2)
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob not in VNS_mechanism.get_family()])
        self.wait(0.1)

        #-----------------------Side Reactions-----------------------

        #descriptions
        text19=Description(text=r"\text{不过}\mathrm{-COR}\text{和}\mathrm{-COOR}\text{的副反应竞争较强，通常不是}\mathrm{VNS}\text{的首选}")
        text20=Description(text=r"\text{以}\mathrm{-COR}\text{为例，烯醇负离子会进攻另一分子}\mathrm{\alpha-}\text{氯代酮的羰基}")
        text21=Description(text=r"\text{加合物可以关环成环氧酮，也就是}\mathrm{Darzens}\text{反应}")
        text22=Description(text=r"\text{也可以脱水，生成}\mathrm{\alpha,\beta-}\text{不饱和酮}")
        text23=Description(text=r"\text{烯醇负离子还可能进攻}\mathrm{C-Cl}\text{键，发生}\mathrm{S_N2}\text{烷基化}")
        text24=Description(text=r"\text{另一个}\mathrm{\alpha-C}\text{上也有}\mathrm{H}\text{时，甚至可能发生}\mathrm{Favorskii}\text{重排}")
        text25=Description(text=r"\text{这些副反应都会与}\mathrm{VNS}\text{争夺底物}")
        text26=Description(text=r"\mathrm{-COOR}\text{不是不能做}\mathrm{VNS}\text{，只是窗口比常用基团窄一些}")
        text27=Description(text=r"\text{而且酯会被氢氧根水解，所以实际要换成}\mathrm{t-BuOK}\text{这类非亲核性强碱}")
        text28=Description(text=r"\text{芳烃缺电子不足或卤代酯相对过量时}")
        text29=Description(text=r"\text{碳负离子会更多地去进攻另一分子酯的羰基}")
        text30=Description(text=r"\text{这时可能发生}\mathrm{Claisen}\text{缩合，生成}\mathrm{\beta-}\text{酮酸酯}")
        text31=Description(text=r"\text{也可能走}\mathrm{Darzens}\text{途径，关环得到环氧酸酯}")
        text32=Description(text=r"\text{所以}\mathrm{SO_2R}\text{、}\mathrm{CN}\text{、}\mathrm{PO(OR)_2}\text{这些基团更干净，更适合}\mathrm{VNS}")
        text33=Description(text=r"\text{常见的吸电子基团有}\mathrm{-COR}\text{、}\mathrm{-COOR}\text{、}\mathrm{-SO_2R}\text{、}\mathrm{-CN}\text{、}\mathrm{-PO(OR)_2}\text{等}")

        #常见吸电子基团总览：酮羰基、酯基、磺酰基、氰基、二烷氧基磷酰基；R 表示底物一侧的通用基团，左侧短横线表示与底物相连的键
        side_ewg_heading=MathTex(r"\text{常见的吸电子基团}",font_size=32,tex_template=mytemplate)

        #酮羰基 -C(=O)R：羰基碳 sp2，O 在 60°、R 在 300°
        side_ewg1=StructuralFormula(name="C1",pos=ORIGIN,text=None)
        side_ewg1.add_atom(name="O1",direction=60*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side_ewg1.add_atom(name="R1",direction=300*DEGREES,text=r"\mathrm{R}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side_ewg1_stub=Line(start=ORIGIN+LEFT*0.6,end=ORIGIN,stroke_width=side_ewg1.attributes.bond_stroke_width,color=side_ewg1.attributes.color)
        side_ewg1_mob=VGroup(side_ewg1,side_ewg1_stub)

        #酯基 -C(=O)OR：羰基碳 sp2，羰基 O 在 60°、酯 O 在 300°，R 在酯 O 的正右方
        side_ewg2=StructuralFormula(name="C1",pos=ORIGIN,text=None)
        side_ewg2.add_atom(name="O1",direction=60*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side_ewg2.add_atom(name="O2",direction=300*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side_ewg2.add_atom(name="R1",direction=0*DEGREES,text=r"\mathrm{R}",
                           bond_type=BondType.NORMAL_BOND,adjacency="O2")
        side_ewg2_stub=Line(start=ORIGIN+LEFT*0.6,end=ORIGIN,stroke_width=side_ewg2.attributes.bond_stroke_width,color=side_ewg2.attributes.color)
        side_ewg2_mob=VGroup(side_ewg2,side_ewg2_stub)

        #磺酰基 -SO2R：S 的四个键成 X 形，O 在 90°/270°，R 在 0°
        side_ewg3=StructuralFormula(name="S1",pos=ORIGIN,text=r"\mathrm{S}")
        side_ewg3.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        side_ewg3.add_atom(name="O2",direction=270*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        side_ewg3.add_atom(name="R1",direction=0*DEGREES,text=r"\mathrm{R}",
                           bond_type=BondType.NORMAL_BOND,adjacency="S1")
        side_ewg3_stub=Line(start=ORIGIN+LEFT*(0.6+side_ewg3.attributes.edge_global),end=ORIGIN+LEFT*side_ewg3.attributes.edge_global,stroke_width=side_ewg3.attributes.bond_stroke_width,color=side_ewg3.attributes.color)
        side_ewg3_mob=VGroup(side_ewg3,side_ewg3_stub)

        #氰基 -C≡N：sp 碳与 N 共线
        side_ewg4=StructuralFormula(name="C1",pos=ORIGIN,text=None)
        side_ewg4.add_atom(name="N1",direction=0*DEGREES,text=r"\mathrm{N}",
                           bond_type=BondType.TRIPLE_BOND,adjacency="C1")
        side_ewg4_stub=Line(start=ORIGIN+LEFT*0.6,end=ORIGIN,stroke_width=side_ewg4.attributes.bond_stroke_width,color=side_ewg4.attributes.color)
        side_ewg4_mob=VGroup(side_ewg4,side_ewg4_stub)

        #二烷氧基磷酰基 -P(=O)(OR)2：P 的四个键按 120°/120°/60°/60° 排布（P=O 在 60°，R 接在 O 上，两个 OR 标签的 O 落在锚点上）
        side_ewg5=StructuralFormula(name="P1",pos=ORIGIN,text=r"\mathrm{P}")
        side_ewg5.add_atom(name="O1",direction=60*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="P1",side=0)
        side_ewg5_OR_label=MathTex(r"\mathrm{OR}",font_size=side_ewg5.attributes.font_size,tex_template=mytemplate)
        side_ewg5_O_char=MathTex(r"\mathrm{O}",font_size=side_ewg5.attributes.font_size,tex_template=mytemplate)
        side_ewg5_OR_offset=RIGHT*(side_ewg5_OR_label.width/2-side_ewg5_O_char.width/2)
        side_ewg5.add_atom(name="O2",direction=240*DEGREES,text=r"\mathrm{OR}",
                           bond_type=BondType.NORMAL_BOND,adjacency="P1",text_offset=side_ewg5_OR_offset)
        side_ewg5.add_atom(name="O3",direction=300*DEGREES,text=r"\mathrm{OR}",
                           bond_type=BondType.NORMAL_BOND,adjacency="P1",text_offset=side_ewg5_OR_offset)
        side_ewg5_stub=Line(start=ORIGIN+LEFT*(0.6+side_ewg5.attributes.edge_global),end=ORIGIN+LEFT*side_ewg5.attributes.edge_global,stroke_width=side_ewg5.attributes.bond_stroke_width,color=side_ewg5.attributes.color)
        side_ewg5_mob=VGroup(side_ewg5,side_ewg5_stub)

        side_ewg_row=VGroup(side_ewg1_mob,side_ewg2_mob,side_ewg3_mob,side_ewg4_mob,side_ewg5_mob).arrange(RIGHT,buff=0.8).move_to([0,-0.55,0])
        side_ewg1_label=MathTex(r"\text{酮羰基}",font_size=30,tex_template=mytemplate).move_to([side_ewg1_mob.get_center()[0],0.98,0])
        side_ewg2_label=MathTex(r"\text{酯基}",font_size=30,tex_template=mytemplate).move_to([side_ewg2_mob.get_center()[0],0.98,0])
        side_ewg3_label=MathTex(r"\text{磺酰基}",font_size=30,tex_template=mytemplate).move_to([side_ewg3_mob.get_center()[0],0.98,0])
        side_ewg4_label=MathTex(r"\text{氰基}",font_size=30,tex_template=mytemplate).move_to([side_ewg4_mob.get_center()[0],0.98,0])
        side_ewg5_label=MathTex(r"\text{二烷氧基磷酰基}",font_size=30,tex_template=mytemplate).move_to([side_ewg5_mob.get_center()[0],0.98,0])
        side_ewg_heading.move_to([0,1.72,0])
        side_ewg_group=VGroup(side_ewg_heading,side_ewg_row,side_ewg1_label,side_ewg2_label,side_ewg3_label,side_ewg4_label,side_ewg5_label)

        #红叉的方框只用来定尺寸和位置，不加入画面
        side_ewg1_cross=Cross(Rectangle(width=max(side_ewg1_mob.width,side_ewg1_label.width)+0.32,height=side_ewg1_label.get_top()[1]-side_ewg1_mob.get_bottom()[1]+0.28).move_to([side_ewg1_mob.get_center()[0],(side_ewg1_label.get_top()[1]+side_ewg1_mob.get_bottom()[1])/2,0]),stroke_color=RED,stroke_width=6)
        side_ewg2_cross=Cross(Rectangle(width=max(side_ewg2_mob.width,side_ewg2_label.width)+0.32,height=side_ewg2_label.get_top()[1]-side_ewg2_mob.get_bottom()[1]+0.28).move_to([side_ewg2_mob.get_center()[0],(side_ewg2_label.get_top()[1]+side_ewg2_mob.get_bottom()[1])/2,0]),stroke_color=RED,stroke_width=6)

        #t33（音频 6.65 s）：常见的吸电子基团——标题与五个基团的结构式一起出现
        self.play(ShowText(text_to=text33,sound="text33.mp3"),FadeIn(side_ewg_group),run_time=1.5)
        self.wait(5.15)

        #副反应（1）：羰基类——烯醇负离子进攻另一分子α-氯代酮的羰基，加合物再关环成环氧酮
        #t19（音频 5.45 s）：先在酮羰基和酯基上打红叉，淡出总览，再画出氯代丙酮
        self.play(ShowText(text_from=text33,text_to=text19,sound="text19.mp3"),
                  Create(side_ewg1_cross),Create(side_ewg2_cross),
                  run_time=1.0)
        self.wait(4.95)
        self.play(FadeOut(side_ewg_group,side_ewg1_cross,side_ewg2_cross),run_time=0.5)

        #氯代丙酮：羰基碳在左、O 向上、H3C 左下；α 碳右下，H 朝右上、H 朝左下、Cl 朝下
        side_mob=StructuralFormula(name="C1",pos=np.array([-0.85,0.2,0]),text=None)
        side_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                          bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        #H3C 标签的 C 在最右，键从右上连入，标签整体左移让 C 落在锚点上
        side_CH3_label=MathTex(r"\mathrm{H_3C}",font_size=side_mob.attributes.font_size,tex_template=mytemplate)
        side_C_char=MathTex(r"\mathrm{C}",font_size=side_mob.attributes.font_size,tex_template=mytemplate)
        side_CH3_offset=LEFT*(side_CH3_label.width/2-side_C_char.width/2)
        side_mob.add_atom(name="C2",direction=210*DEGREES,text=r"\mathrm{H_3C}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side_CH3_offset)
        side_mob.add_atom(name="C3",direction=330*DEGREES,text=None,
                          bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side_mob.add_atom(name="H1",direction=30*DEGREES,text=r"\mathrm{H}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C3")
        side_mob.add_atom(name="H2",direction=210*DEGREES,text=r"\mathrm{H}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C3")
        side_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C3")

        #HO- 接在右上那个 α-H 的外面；标签写 OH 让 O 在最左，键才不会穿过标签里的 H
        side_H1_pos=np.array(side_mob.atomic_clusters["H1"]["pos"])
        side_HO_pos=side_H1_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side_mob.attributes.length_global
        side_HO_label=MathTex(r"\mathrm{OH}",font_size=side_mob.attributes.font_size,tex_template=mytemplate)
        side_O_char=MathTex(r"\mathrm{O}",font_size=side_mob.attributes.font_size,tex_template=mytemplate)
        side_HO_offset=RIGHT*(side_HO_label.width/2-side_O_char.width/2)
        side_HO_mob=AtomicCluster(text=r"\mathrm{OH}",pos=side_HO_pos,text_offset=side_HO_offset,
                                  attributes=side_mob.attributes)

        self.play(Create(side_mob),
                  ShowText(text_from=text19,text_to=text20,sound="text20.mp3"),
                  run_time=1.2)

        #HO- 等 Create 之后再注册进结构式：先注册的话 Create 会连它一起画出来，FadeIn 就重复了；
        #注册后要显式 add，否则它只在结构式组里、屏幕上不渲染
        side_mob.register_atom(name="HO",mobject=side_HO_mob)
        side_mob.add_charge(text="HO",pos=UR,charge_type=ChargeType.NEGATIVE)
        side_HO_negative=side_mob.charges["HO"]
        self.add(side_HO_mob,side_HO_negative)
        self.play(FadeIn(side_HO_mob),FadeIn(side_HO_negative),run_time=0.5)
        self.wait(1.05)

        #t20（音频 5.59 s）：HO- 拔 α-H，水离开，第二分子氯代丙酮出现，碳负离子进攻它的羰基
        #拔 α-H：O 的负电荷变成 O-H 键，C-H 键的电子留成 α 碳上的负电荷
        side_C3_H1_bond=side_mob.bond_lookup.between("C3","H1")
        side_C1_O1_double=side_mob.bond_lookup.between("C1","O1")
        side_C1_C3_single=side_mob.bond_lookup.between("C1","C3")
        side_HO_H1_bond=side_mob.build_bond(start="HO",end="H1",bond_type=BondType.NORMAL_BOND)
        side_C1_O1_single=side_mob.build_bond(start="C1",end="O1",bond_type=BondType.NORMAL_BOND)
        side_C1_C3_double=side_mob.build_bond(start="C1",end="C3",bond_type=BondType.DOUBLE_BOND,side=1,start_side_edge=True,end_side_edge=True)
        side_O1_negative=side_mob.build_charge(text="O1",pos=UL,charge_type=ChargeType.NEGATIVE)
        #C-H 键的电子变成 C1=C3 的一根线；C=O 双键的一根线变成羰基氧上的负电荷
        step_side_deprotonation=ElectronMigrationStep(
            replace=[(side_HO_negative,side_HO_H1_bond),
                     BondLinePair(source=VGroup(side_C1_C3_single,side_C3_H1_bond),
                                  target=side_C1_C3_double),
                     (side_C1_O1_double,VGroup(side_C1_O1_single,side_O1_negative))],
        )
        self.play(side_mob.electron_migration(steps=[step_side_deprotonation],run_time=1.0))

        #水离开，留下碳负离子
        side_H1_mob=side_mob.atomic_clusters["H1"][Mobject]
        side_H2O_mob=AtomicCluster(text=r"\mathrm{H_2O}",pos=side_HO_pos+np.array([0.1,0.35,0]),
                                   attributes=side_mob.attributes)
        self.play(ReplacementTransform(VGroup(side_HO_mob,side_H1_mob,side_HO_H1_bond),side_H2O_mob),run_time=0.6)
        side_mob.remove(side_HO_mob,side_H1_mob,side_HO_H1_bond)
        self.play(FadeOut(side_H2O_mob),run_time=0.4)
        side_mob.remove(side_H2O_mob)

        #第二分子氯代丙酮：羰基碳 C4 在 C3 右上 30°；sp2 的三个方向 O(150°)、H3C(270°)、CH2Cl(30°) 互成 120°，Cl 在 CH2Cl 的 330°
        side_C3_pos=np.array(side_mob.atomic_clusters["C3"]["pos"])
        side_C4_pos=side_C3_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side_mob.attributes.length_global
        side_mob.atomic_clusters["C4"]={Mobject:None,"pos":side_C4_pos,"adj":[],Bond:[]}
        side_mob.add_atom(name="O2",direction=150*DEGREES,text=r"\mathrm{O}",
                          bond_type=BondType.DOUBLE_BOND,adjacency="C4",side=0)
        side_mob.add_atom(name="C5",direction=270*DEGREES,text=r"\mathrm{H_3C}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side_CH3_offset)
        side_mob.add_atom(name="C6",direction=30*DEGREES,text=None,
                          bond_type=BondType.NORMAL_BOND,adjacency="C4")
        side_mob.add_atom(name="Cl2",direction=330*DEGREES,text=r"\mathrm{Cl}",
                          bond_type=BondType.NORMAL_BOND,adjacency="C6")
        side_b_mobs=VGroup(
            side_mob.atomic_clusters["O2"][Mobject],
            side_mob.atomic_clusters["C5"][Mobject],
            side_mob.atomic_clusters["Cl2"][Mobject],
            side_mob.bond_lookup.between("C4","O2"),
            side_mob.bond_lookup.between("C4","C5"),
            side_mob.bond_lookup.between("C4","C6"),
            side_mob.bond_lookup.between("C6","Cl2"),
        )
        #同上：迁移之后新建的对象要显式 add 才会渲染
        self.add(*side_b_mobs)
        self.play(*[FadeIn(mob) for mob in side_b_mobs],run_time=0.8)

        #碳负离子进攻羰基：C3-C4 成键，C=O 变 C-O⁻
        side_C3_C4_bond=side_mob.build_bond(start="C3",end="C4",bond_type=BondType.NORMAL_BOND)
        side_C1_O1_double2=side_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side_C1_C3_single2=side_mob.build_bond(start="C1",end="C3",bond_type=BondType.NORMAL_BOND)
        side_C4_O2_double=side_mob.bond_lookup.between("C4","O2")
        side_C4_O2_single=side_mob.build_bond(start="C4",end="O2",bond_type=BondType.NORMAL_BOND)
        side_O2_negative=side_mob.build_charge(text="O2",pos=UR,charge_type=ChargeType.NEGATIVE)
        #先由 O 上的负电荷与 C1-O1 单键恢复 C1=O1，再由 C1=C3 的一根线成新的 C3-C4 键，最后对方羰基pi电子上氧
        step_side_attack=ElectronMigrationStep(
            replace=[(VGroup(side_C1_O1_single,side_O1_negative),side_C1_O1_double2),
                     BondLinePair(source=side_C1_C3_double,
                                  target=VGroup(side_C1_C3_single2,side_C3_C4_bond)),
                     (side_C4_O2_double,VGroup(side_C4_O2_single,side_O2_negative))],
        )
        self.play(side_mob.electron_migration(steps=[step_side_attack],run_time=1.2))
        self.wait(1.59)

        #t21（音频 4.25 s）：醇盐进攻第二分子的 CH2Cl——两个 Cl 都在羟基邻位，但伯碳的 Cl 更容易被挤走
        #关环前把醇盐 O 绕 C4 转 -60°（150°→90°）：与 C6 成 60° 好关环，同时正对 C6 的背面（Cl 在 330°）
        self.play(side_mob.rotate_atoms(atom_names=["O2"],center="C4",angle=-60*DEGREES,run_time=0.4),
                  ShowText(text_from=text20,text_to=text21,sound="text21.mp3"))
        side_C6_Cl2_bond=side_mob.bond_lookup.between("C6","Cl2")
        side_O2_C6_bond=side_mob.build_bond(start="O2",end="C6",bond_type=BondType.NORMAL_BOND)
        side_Cl2_negative=side_mob.build_charge(text="Cl2",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_closure=ElectronMigrationStep(
            replace=[(side_O2_negative,side_O2_C6_bond),
                     (side_C6_Cl2_bond,side_Cl2_negative)],
        )
        self.play(side_mob.electron_migration(steps=[step_side_closure],run_time=1.2))

        #Cl- 离去
        side_Cl2_mob=side_mob.atomic_clusters["Cl2"][Mobject]
        self.play(FadeOut(side_Cl2_mob,side_Cl2_negative),run_time=0.6)
        side_mob.remove(side_Cl2_mob,side_Cl2_negative)
        side_mob.charges.pop("Cl2",None)
        self.wait(2.05)

        #t22（音频 3.62 s）：加合物脱水成 α,β-不饱和酮（E1cb：碱拔 α-H → 烯醇负离子 → 排 OH⁻）
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text21 and mob not in VNS_mechanism.get_family()],run_time=0.4)

        #加合物：C1(=O1)-C3(H2)(Cl1)，C3-C4 成键；C4 上带 OH、CH3 和 CH2Cl
        side2_mob=StructuralFormula(name="C1",pos=np.array([-0.85,0.2,0]),text=None)
        side2_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side2_mob.add_atom(name="C2",direction=210*DEGREES,text=r"\mathrm{H_3C}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side_CH3_offset)
        side2_mob.add_atom(name="C3",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side2_mob.add_atom(name="H2",direction=210*DEGREES,text=r"\mathrm{H}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C3")
        side2_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C3")
        side2_C3_pos=np.array(side2_mob.atomic_clusters["C3"]["pos"])
        side2_C4_pos=side2_C3_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side2_mob.attributes.length_global
        side2_mob.atomic_clusters["C4"]={Mobject:None,"pos":side2_C4_pos,"adj":[],Bond:[]}
        #右侧的甲基写成 CH3（C 在最左），标签整体右移让 C 落在锚点上
        side2_CH3R_label=MathTex(r"\mathrm{CH_3}",font_size=side2_mob.attributes.font_size,tex_template=mytemplate)
        side2_CH3R_offset=RIGHT*(side2_CH3R_label.width/2-side_C_char.width/2)
        side2_mob.add_atom(name="C5",direction=270*DEGREES,text=r"\mathrm{CH_3}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side2_CH3R_offset)
        side2_mob.add_atom(name="C6",direction=30*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C4")
        side2_mob.add_atom(name="Cl2",direction=330*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C6")
        #羟基写成一个原子团 HO（O 在最右、落在锚点上，H 朝左避开 C4 一侧）
        side2_HO_label=MathTex(r"\mathrm{HO}",font_size=side2_mob.attributes.font_size,tex_template=mytemplate)
        side2_O_char=MathTex(r"\mathrm{O}",font_size=side2_mob.attributes.font_size,tex_template=mytemplate)
        side2_HO_offset=LEFT*(side2_HO_label.width/2-side2_O_char.width/2)
        side2_mob.add_atom(name="O2",direction=150*DEGREES,text=r"\mathrm{HO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side2_HO_offset)
        side2_mob.add_bond(start="C3",end="C4",bond_type=BondType.NORMAL_BOND)
        self.play(Create(side2_mob,run_time=0.5),ShowText(text_from=text21,text_to=text22,sound="text22.mp3"))

        #脱水后 C4 变 sp2：先把 CH3 与 CH2Cl 临时转到互成 120° 的位置
        self.play(side2_mob.rotate_atoms(atom_names=["C5"],center="C4",angle=60*DEGREES,run_time=0.25),
                  side2_mob.rotate_atoms(atom_names=["C6","Cl2"],center="C4",angle=60*DEGREES,run_time=0.25))

        #HO- 从 H2 外侧靠近（标签写 HO，键正对右端的 O）
        side2_C3_pos=np.array(side2_mob.atomic_clusters["C3"]["pos"])
        side2_H2_pos=np.array(side2_mob.atomic_clusters["H2"]["pos"])
        side2_H2_dir=(side2_H2_pos-side2_C3_pos)/np.linalg.norm(side2_H2_pos-side2_C3_pos)
        side2_HO_pos=side2_H2_pos+side2_H2_dir*side2_mob.attributes.length_global
        side2_HO_mob=AtomicCluster(text=r"\mathrm{HO}",pos=side2_HO_pos,text_offset=side2_HO_offset,
                                   attributes=side2_mob.attributes)
        side2_mob.register_atom(name="HO",mobject=side2_HO_mob)
        side2_mob.add_charge(text="HO",pos=UR,charge_type=ChargeType.NEGATIVE)
        side2_HO_negative=side2_mob.charges["HO"]
        self.add(side2_HO_mob,side2_HO_negative)
        self.play(FadeIn(side2_HO_mob),FadeIn(side2_HO_negative),run_time=0.3)

        #第一步：碱拔 α-H——O 的负电荷变成 O-H 键；C1=O 变 C1-O⁻、C1-C3 变双键，负电荷落在羰基氧上（烯醇负离子）
        side2_C3_H2_bond=side2_mob.bond_lookup.between("C3","H2")
        side2_HO_H2_bond=side2_mob.build_bond(start="HO",end="H2",bond_type=BondType.NORMAL_BOND)
        side2_C1_O1_double=side2_mob.bond_lookup.between("C1","O1")
        side2_C1_C3_single=side2_mob.bond_lookup.between("C1","C3")
        side2_C1_O1_single=side2_mob.build_bond(start="C1",end="O1",bond_type=BondType.NORMAL_BOND)
        side2_C1_C3_double=side2_mob.build_bond(start="C1",end="C3",bond_type=BondType.DOUBLE_BOND,side=1,start_side_edge=True,end_side_edge=True)
        side2_O1_negative=side2_mob.build_charge(text="O1",pos=UL,charge_type=ChargeType.NEGATIVE)
        #C-H 键的电子变成 C1=C3 的一根线；C=O 双键的一根线变成羰基氧上的负电荷
        step_side_enolate=ElectronMigrationStep(
            replace=[(side2_HO_negative,side2_HO_H2_bond),
                     BondLinePair(source=VGroup(side2_C1_C3_single,side2_C3_H2_bond),
                                  target=side2_C1_C3_double),
                     (side2_C1_O1_double,VGroup(side2_C1_O1_single,side2_O1_negative))],
        )
        self.play(side2_mob.electron_migration(steps=[step_side_enolate],run_time=0.6))

        #碱变成水（就地生成，不再挪位置）
        side2_H2_mob=side2_mob.atomic_clusters["H2"][Mobject]
        side2_H2O_mob=AtomicCluster(text=r"\mathrm{H_2O}",
                                    pos=side2_HO_pos+np.array([0.1,0.35,0]),
                                    attributes=side2_mob.attributes)
        self.play(ReplacementTransform(VGroup(side2_HO_mob,side2_H2_mob,side2_HO_H2_bond),side2_H2O_mob),run_time=0.25)
        side2_mob.remove(side2_HO_mob,side2_H2_mob,side2_HO_H2_bond)

        #第二步：β-消除——O 上的负电荷变回 C=O，双键从 C1=C3 平移到 C3=C4，C-O 键的电子留成 OH- 的负电荷
        side2_C3_C4_single=side2_mob.bond_lookup.between("C3","C4")
        side2_C3_C4_double=side2_mob.build_bond(start="C3",end="C4",bond_type=BondType.DOUBLE_BOND,side=1,start_side_edge=True,end_side_edge=True)
        side2_C1_C3_single2=side2_mob.build_bond(start="C1",end="C3",bond_type=BondType.NORMAL_BOND)
        side2_C1_O1_double2=side2_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side2_C4_O2_bond=side2_mob.bond_lookup.between("C4","O2")
        side2_O2_negative=side2_mob.build_charge(text="O2",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_beta_elimination=ElectronMigrationStep(
            replace=[(VGroup(side2_C1_O1_single,side2_O1_negative),side2_C1_O1_double2),
                     BondLinePair(source=VGroup(side2_C1_C3_double,side2_C3_C4_single),
                                  target=VGroup(side2_C1_C3_single2,side2_C3_C4_double)),
                     (side2_C4_O2_bond,side2_O2_negative)],
        )
        self.play(side2_mob.electron_migration(steps=[step_side_beta_elimination],run_time=0.6))

        #离去的 OH- 移到 Cl 正上方
        side2_O2_mob=side2_mob.atomic_clusters["O2"][Mobject]
        side2_OH_move=np.array(side2_mob.atomic_clusters["Cl1"]["pos"])+UP*2.8-side2_O2_mob.get_center()
        self.play(side2_O2_mob.animate.shift(side2_OH_move),
                  side2_O2_negative.animate.shift(side2_OH_move),run_time=0.3)
        side2_mob.atomic_clusters["O2"]["pos"]=np.array(side2_mob.atomic_clusters["O2"]["pos"])+side2_OH_move
        self.wait(0.42)

        #t23（音频 5.16 s）：碳负离子也可能进攻 C-Cl 键，发生 SN2 烷基化，生成 1,4-二羰基化合物
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text22 and mob not in VNS_mechanism.get_family()],run_time=0.4)

        #左边是氯代丙酮的烯醇负离子：羰基氧带负电荷、C1=C3 是双键（α 碳上的氢已经拔掉）
        side3_mob=StructuralFormula(name="C1",pos=np.array([-0.85,0.2,0]),text=None)
        side3_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side3_mob.add_atom(name="C2",direction=210*DEGREES,text=r"\mathrm{H_3C}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side_CH3_offset)
        side3_mob.add_atom(name="C3",direction=330*DEGREES,text=None,
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=1,start_side_edge=True,end_side_edge=True)
        side3_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C3")
        side3_mob.add_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        side3_O1_negative=side3_mob.charges["O1"]
        #右边分子：C6 是被进攻的碳；Cl2 一开始就在 30°（与 C3-C6 共线，背面进攻，无需再转）
        side3_C3_pos=np.array(side3_mob.atomic_clusters["C3"]["pos"])
        side3_C6_pos=side3_C3_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side3_mob.attributes.length_global
        side3_mob.atomic_clusters["C6"]={Mobject:None,"pos":side3_C6_pos,"adj":[],Bond:[]}
        side3_mob.add_atom(name="Cl2",direction=330*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C6")
        side3_mob.add_atom(name="C4",direction=90*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C6")
        side3_mob.add_atom(name="O2",direction=30*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C4",side=0)
        side3_mob.add_atom(name="C5",direction=150*DEGREES,text=r"\mathrm{H_3C}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side_CH3_offset)
        self.play(Create(side3_mob,run_time=0.8),ShowText(text_from=text22,text_to=text23,sound="text23.mp3"))

        #SN2：先由 O 上的负电荷与 C1-O1 单键恢复 C1=O，再由 C1=C3 的一根线成 C3-C6 键，C6-Cl2 的电子留成 Cl-
        side3_C3_C6_bond=side3_mob.build_bond(start="C3",end="C6",bond_type=BondType.NORMAL_BOND)
        side3_C1_O1_single=side3_mob.bond_lookup.between("C1","O1")
        side3_C1_O1_double=side3_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side3_C1_C3_double=side3_mob.bond_lookup.between("C1","C3")
        side3_C1_C3_single=side3_mob.build_bond(start="C1",end="C3",bond_type=BondType.NORMAL_BOND)
        side3_C6_Cl2_bond=side3_mob.bond_lookup.between("C6","Cl2")
        side3_Cl2_negative=side3_mob.build_charge(text="Cl2",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_alkylation=ElectronMigrationStep(
            replace=[(VGroup(side3_C1_O1_single,side3_O1_negative),side3_C1_O1_double),
                     BondLinePair(source=side3_C1_C3_double,
                                  target=VGroup(side3_C1_C3_single,side3_C3_C6_bond)),
                     (side3_C6_Cl2_bond,side3_Cl2_negative)],
        )
        self.play(side3_mob.electron_migration(steps=[step_side_alkylation],run_time=1.2))

        #Cl- 离去
        side3_Cl2_mob=side3_mob.atomic_clusters["Cl2"][Mobject]
        self.play(FadeOut(side3_Cl2_mob,side3_Cl2_negative),run_time=0.4)
        side3_mob.remove(side3_Cl2_mob,side3_Cl2_negative)
        side3_mob.charges.pop("Cl2",None)
        self.wait(2.36)

        #t24（音频 4.94 s）：另一个 α-C（CH3）上也有 H 时，可发生 Favorskii 重排——分子内关成环丙酮，再开环成羧酸盐
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text23 and mob not in VNS_mechanism.get_family()],run_time=0.3)

        #氯代丙酮：羰基碳 C1、O 向上；CH3 的碳 C2 在左下（带一个显式 H1），CH2Cl 的碳 C3 在右下（只画一个 Cl1，在右上 30°）
        side4_mob=StructuralFormula(name="C1",pos=np.array([-0.3,0.7,0]),text=None)
        side4_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side4_mob.add_atom(name="C2",direction=210*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side4_mob.add_atom(name="H1",direction=150*DEGREES,text=r"\mathrm{H}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C2")
        side4_mob.add_atom(name="C3",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side4_mob.add_atom(name="Cl1",direction=30*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C3")
        self.play(Create(side4_mob,run_time=0.4),ShowText(text_from=text23,text_to=text24,sound="text24.mp3"))

        #HO- 从 H1 外侧靠近（标签写 HO，让键正对右端的 O）
        side4_C2_pos=np.array(side4_mob.atomic_clusters["C2"]["pos"])
        side4_H1_pos=np.array(side4_mob.atomic_clusters["H1"]["pos"])
        side4_H1_dir=(side4_H1_pos-side4_C2_pos)/np.linalg.norm(side4_H1_pos-side4_C2_pos)
        side4_HO_pos=side4_H1_pos+side4_H1_dir*side4_mob.attributes.length_global
        side4_HO_label=MathTex(r"\mathrm{HO}",font_size=side4_mob.attributes.font_size,tex_template=mytemplate)
        side4_O_char=MathTex(r"\mathrm{O}",font_size=side4_mob.attributes.font_size,tex_template=mytemplate)
        side4_HO_offset=LEFT*(side4_HO_label.width/2-side4_O_char.width/2)
        side4_HO_mob=AtomicCluster(text=r"\mathrm{HO}",pos=side4_HO_pos,text_offset=side4_HO_offset,
                                   attributes=side4_mob.attributes)
        side4_mob.register_atom(name="HO",mobject=side4_HO_mob)
        side4_mob.add_charge(text="HO",pos=UR,charge_type=ChargeType.NEGATIVE)
        side4_HO_negative=side4_mob.charges["HO"]
        self.add(side4_HO_mob,side4_HO_negative)
        self.play(FadeIn(side4_HO_mob),FadeIn(side4_HO_negative),run_time=0.2)

        #拔 CH3 上的 α-H：O 的负电荷变成 O-H 键，C-H 键的电子留成 C2 上的负电荷
        side4_C2_H1_bond=side4_mob.bond_lookup.between("C2","H1")
        side4_C1_O1_double=side4_mob.bond_lookup.between("C1","O1")
        side4_C1_C2_single=side4_mob.bond_lookup.between("C1","C2")
        side4_HO_H1_bond=side4_mob.build_bond(start="HO",end="H1",bond_type=BondType.NORMAL_BOND)
        side4_C1_O1_single=side4_mob.build_bond(start="C1",end="O1",bond_type=BondType.NORMAL_BOND)
        side4_C1_C2_double=side4_mob.build_bond(start="C1",end="C2",bond_type=BondType.DOUBLE_BOND,side=1,start_side_edge=True,end_side_edge=True)
        side4_O1_negative=side4_mob.build_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        #C-H 键的电子变成 C1=C2 的一根线；C=O 双键的一根线变成羰基氧上的负电荷
        step_side_favorskii_deprotonation=ElectronMigrationStep(
            replace=[(side4_HO_negative,side4_HO_H1_bond),
                     BondLinePair(source=VGroup(side4_C1_C2_single,side4_C2_H1_bond),
                                  target=side4_C1_C2_double),
                     (side4_C1_O1_double,VGroup(side4_C1_O1_single,side4_O1_negative))],
        )
        self.play(side4_mob.electron_migration(steps=[step_side_favorskii_deprotonation],run_time=0.5))

        #水离开，留下 CH3 一侧的碳负离子
        side4_H1_mob=side4_mob.atomic_clusters["H1"][Mobject]
        side4_H2O_mob=AtomicCluster(text=r"\mathrm{H_2O}",pos=side4_HO_pos+np.array([0.1,0.35,0]),
                                    attributes=side4_mob.attributes)
        self.play(ReplacementTransform(VGroup(side4_HO_mob,side4_H1_mob,side4_HO_H1_bond),side4_H2O_mob),run_time=0.25)
        side4_mob.remove(side4_HO_mob,side4_H1_mob,side4_HO_H1_bond)

        #水消失的同时把 C1=C2 与右侧的 C3 各转 30°，为分子内进攻摆好位置
        #夹角由 120° 收拢到 60° 的过程中，C1=C2 双键短线两端随夹角逐渐缩进（各 0.08→0.2），收拢前保持默认长度
        def side4_trim_short_line(mob):
            side4_vec12=np.array(side4_mob.atomic_clusters["C2"]["pos"])-np.array(side4_mob.atomic_clusters["C1"]["pos"])
            side4_vec13=np.array(side4_mob.atomic_clusters["C3"]["pos"])-np.array(side4_mob.atomic_clusters["C1"]["pos"])
            side4_angle=np.degrees(np.arccos(np.dot(side4_vec12,side4_vec13)/(np.linalg.norm(side4_vec12)*np.linalg.norm(side4_vec13))))
            side4_extra=max(0,min(1,(120-side4_angle)/60))*(0.2-0.08)*side4_mob.attributes.length_global
            side4_dir=side4_vec12/np.linalg.norm(side4_vec12)
            side4_short_line=mob.submobjects[0].submobjects[1]
            side4_short_line.put_start_and_end_on(side4_short_line.get_start()+side4_dir*side4_extra,side4_short_line.get_end()-side4_dir*side4_extra)
        self.play(FadeOut(side4_H2O_mob),
                  side4_mob.rotate_atoms(atom_names=["C2"],center="C1",angle=30*DEGREES,run_time=0.2),
                  side4_mob.rotate_atoms(atom_names=["C3","Cl1"],center="C1",angle=-30*DEGREES,run_time=0.2),
                  UpdateFromFunc(side4_C1_C2_double,side4_trim_short_line),
                  run_time=0.2)
        side4_mob.remove(side4_H2O_mob)

        #分子内 SN2：C2 进攻 C3，关成环丙酮，Cl- 离去
        side4_C2_C3_bond=side4_mob.build_bond(start="C2",end="C3",bond_type=BondType.NORMAL_BOND)
        side4_C1_O1_double2=side4_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side4_C1_C2_single2=side4_mob.build_bond(start="C1",end="C2",bond_type=BondType.NORMAL_BOND)
        side4_C3_Cl1_bond=side4_mob.bond_lookup.between("C3","Cl1")
        side4_Cl1_negative=side4_mob.build_charge(text="Cl1",pos=UR,charge_type=ChargeType.NEGATIVE)
        #先由 O 上的负电荷与 C1-O1 单键恢复 C1=O，再由 C1=C2 的一根线成新的 C2-C3 键，最后 C3-Cl 变 Cl-
        step_side_favorskii_closure=ElectronMigrationStep(
            replace=[(VGroup(side4_C1_O1_single,side4_O1_negative),side4_C1_O1_double2),
                     BondLinePair(source=side4_C1_C2_double,
                                  target=VGroup(side4_C1_C2_single2,side4_C2_C3_bond)),
                     (side4_C3_Cl1_bond,side4_Cl1_negative)],
        )
        self.play(side4_mob.electron_migration(steps=[step_side_favorskii_closure],run_time=0.55))

        #Cl- 离去
        side4_Cl1_mob=side4_mob.atomic_clusters["Cl1"][Mobject]
        self.play(FadeOut(side4_Cl1_mob,side4_Cl1_negative),run_time=0.2)
        side4_mob.remove(side4_Cl1_mob,side4_Cl1_negative)
        side4_mob.charges.pop("Cl1",None)

        #开环：另一分子 HO- 进攻环丙酮的羰基碳 C1——O2 落在 C1 的 330°，H2 朝 270°（后面交给 C3）
        side4_C1_pos=np.array(side4_mob.atomic_clusters["C1"]["pos"])
        side4_O2_pos=side4_C1_pos+np.array([np.cos(330*DEGREES),np.sin(330*DEGREES),0])*side4_mob.attributes.length_global
        side4_H2_pos=side4_O2_pos+np.array([np.cos(270*DEGREES),np.sin(270*DEGREES),0])*side4_mob.attributes.length_global
        side4_O2_mob=AtomicCluster(text=r"\mathrm{O}",pos=side4_O2_pos,attributes=side4_mob.attributes)
        side4_H2_mob=AtomicCluster(text=r"\mathrm{H}",pos=side4_H2_pos,attributes=side4_mob.attributes)
        side4_mob.register_atom(name="O2",mobject=side4_O2_mob)
        side4_mob.register_atom(name="H2",mobject=side4_H2_mob,adjacency="O2",bond_type=BondType.NORMAL_BOND)
        side4_O2_H2_bond=side4_mob.bond_lookup.between("O2","H2")
        side4_mob.add_charge(text="O2",pos=UR,charge_type=ChargeType.NEGATIVE)
        side4_O2_negative=side4_mob.charges["O2"]
        #HO- 出现的同时把三元环整体转 -30°（C2 240°→210°、C3 300°→270°），开环后羧基的三个键正好 120°
        self.add(side4_O2_mob,side4_H2_mob,side4_O2_H2_bond,side4_O2_negative)
        self.play(FadeIn(side4_O2_mob),FadeIn(side4_H2_mob),FadeIn(side4_O2_H2_bond),FadeIn(side4_O2_negative),
                  side4_mob.rotate_atoms(atom_names=["C2","C3"],center="C1",angle=-30*DEGREES,run_time=0.2),
                  run_time=0.2)

        #HO- 进攻羰基碳：O2 的负电荷变成 C1-O2 键，C1=O1 的一根线变成 O1 上的负电荷（四面体中间体）
        side4_C1_O2_bond=side4_mob.build_bond(start="C1",end="O2",bond_type=BondType.NORMAL_BOND)
        side4_C1_O1_double_open=side4_mob.bond_lookup.between("C1","O1")
        side4_C1_O1_single_open=side4_mob.build_bond(start="C1",end="O1",bond_type=BondType.NORMAL_BOND)
        side4_O1_negative_open=side4_mob.build_charge(text="O1",pos=UL,charge_type=ChargeType.NEGATIVE)
        step_side_favorskii_attack=ElectronMigrationStep(
            replace=[(side4_O2_negative,side4_C1_O2_bond),
                     (side4_C1_O1_double_open,VGroup(side4_C1_O1_single_open,side4_O1_negative_open))],
        )
        self.play(side4_mob.electron_migration(steps=[step_side_favorskii_attack],run_time=0.45))

        #三元环打开：C1-C3 键的电子留成 C3 上的负电荷，O1 的负电荷与 C1-O1 单键恢复 C1=O1
        side4_C1_C3_bond=side4_mob.bond_lookup.between("C1","C3")
        side4_C1_O1_double_open2=side4_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side4_C3_negative=side4_mob.build_charge(text="C3",pos=DL,charge_type=ChargeType.NEGATIVE_COORDINATE)
        step_side_favorskii_open=ElectronMigrationStep(
            replace=[(VGroup(side4_C1_O1_single_open,side4_O1_negative_open),side4_C1_O1_double_open2),
                     (side4_C1_C3_bond,side4_C3_negative)],
        )
        self.play(side4_mob.electron_migration(steps=[step_side_favorskii_open],run_time=0.5))

        #开环后 C3 绕 C2 转 -60°，把 C1-C2-C3 的 60° 键角张成 120°；同时溶剂水分子从下方出现
        #水分子：H3 在 C=O 正下方（正好是 C3-H3 键的落点），O3 在 H3 的右下 30°（正好在羧基 H2 正下方），H4 在 O3 的右上 30°
        side4_O3_pos=side4_H2_pos+DOWN*side4_mob.attributes.length_global
        side4_H3_pos=side4_O3_pos+np.array([np.cos(150*DEGREES),np.sin(150*DEGREES),0])*side4_mob.attributes.length_global
        side4_H4_pos=side4_O3_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side4_mob.attributes.length_global
        side4_O3_mob=AtomicCluster(text=r"\mathrm{O}",pos=side4_O3_pos,attributes=side4_mob.attributes)
        side4_H3_mob=AtomicCluster(text=r"\mathrm{H}",pos=side4_H3_pos,attributes=side4_mob.attributes)
        side4_H4_mob=AtomicCluster(text=r"\mathrm{H}",pos=side4_H4_pos,attributes=side4_mob.attributes)
        side4_mob.register_atom(name="O3",mobject=side4_O3_mob)
        side4_mob.register_atom(name="H3",mobject=side4_H3_mob,adjacency="O3",bond_type=BondType.NORMAL_BOND)
        side4_mob.register_atom(name="H4",mobject=side4_H4_mob,adjacency="O3",bond_type=BondType.NORMAL_BOND)
        side4_O3_H3_bond=side4_mob.bond_lookup.between("O3","H3")
        side4_O3_H4_bond=side4_mob.bond_lookup.between("O3","H4")
        self.add(side4_O3_mob,side4_H3_mob,side4_H4_mob,side4_O3_H3_bond,side4_O3_H4_bond)
        self.play(FadeIn(side4_O3_mob),FadeIn(side4_H3_mob),FadeIn(side4_H4_mob),
                  FadeIn(side4_O3_H3_bond),FadeIn(side4_O3_H4_bond),
                  side4_mob.rotate_atoms(atom_names=["C3"],center="C2",angle=-60*DEGREES,run_time=0.2),
                  run_time=0.2)

        #分子间质子转移1：溶剂水给 C3 质子——C3 的负电荷变成 C3-H3 键，O3-H3 键的电子留成 O3 上的负电荷
        side4_C3_pos=np.array(side4_mob.atomic_clusters["C3"]["pos"])
        side4_C3_H3_target=side4_C3_pos+np.array([np.cos(330*DEGREES),np.sin(330*DEGREES),0])*side4_mob.attributes.length_global
        side4_H3_current=np.array(side4_mob.atomic_clusters["H3"]["pos"])
        side4_C3_H3_bond=Bond(bond_type=BondType.NORMAL_BOND,
                              start=side4_C3_pos,end=side4_C3_H3_target,
                              start_edge=False,end_edge=True,
                              attributes=side4_mob.attributes,
                              atom1="C3",atom2="H3")
        side4_O3_negative=side4_mob.build_charge(text="O3",pos=UL,charge_type=ChargeType.NEGATIVE)
        step_side_favorskii_c3_protonation=ElectronMigrationStep(
            replace=[(side4_mob.charges["C3"],side4_C3_H3_bond),
                     (side4_O3_H3_bond,side4_O3_negative)],
        )
        self.play(side4_H3_mob.animate.shift(side4_C3_H3_target-side4_H3_current),
                  side4_mob.electron_migration(steps=[step_side_favorskii_c3_protonation],run_time=0.3),
                  run_time=0.3)
        side4_mob.atomic_clusters["H3"]["pos"]=side4_C3_H3_target

        #中间生成的 OH- 先绕 O3 顺时针转 60°：H4 从 O3 的右上 30° 转到右下 30°，再去拔羧基上的 H
        self.play(side4_mob.rotate_atoms(atom_names=["H4"],center="O3",angle=-60*DEGREES,run_time=0.2),run_time=0.2)

        #分子间质子转移2：转位后的 OH- 夺走羧酸 O2-H2 的质子——O3 的负电荷变成 O3-H2 键，O2-H2 键的电子留成羧基 O2 上的负电荷
        side4_O3_H2_target=side4_O3_pos+UP*side4_mob.attributes.length_global
        side4_H2_current=np.array(side4_mob.atomic_clusters["H2"]["pos"])
        side4_O3_H2_bond=Bond(bond_type=BondType.NORMAL_BOND,
                              start=side4_O3_pos,end=side4_O3_H2_target,
                              start_edge=True,end_edge=True,
                              attributes=side4_mob.attributes,
                              atom1="O3",atom2="H2")
        side4_O2_carboxylate=side4_mob.build_charge(text="O2",pos=DR,charge_type=ChargeType.NEGATIVE)
        step_side_favorskii_acid_deprotonation=ElectronMigrationStep(
            replace=[(side4_mob.charges["O3"],side4_O3_H2_bond),
                     (side4_O2_H2_bond,side4_O2_carboxylate)],
        )
        self.play(side4_H2_mob.animate.shift(side4_O3_H2_target-side4_H2_current),
                  side4_mob.electron_migration(steps=[step_side_favorskii_acid_deprotonation],run_time=0.3),
                  run_time=0.3)
        side4_mob.atomic_clusters["H2"]["pos"]=side4_O3_H2_target
        self.wait(0.19)

        #t25（音频 3.38 s）：这些副反应都会与 VNS 争夺底物（画面收回到标题）
        self.play(ShowText(text_from=text24,text_to=text25,sound="text25.mp3"))
        self.wait(3.38)
        self.play(FadeOut(side4_mob),run_time=0.5)
        self.wait(0.5)

        #t26（音频 5.18 s）：酯基不是不能做 VNS，只是窗口更窄——画出 α-氯代乙酸乙酯
        side5_mob=StructuralFormula(name="C1",pos=np.array([-0.1,0.3,0]),text=None)
        side5_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        #EtO 标签的 O 在最右，键从右侧连入，标签整体左移让 O 落在锚点上
        side5_EtO_label=MathTex(r"\mathrm{EtO}",font_size=side5_mob.attributes.font_size,tex_template=mytemplate)
        side5_O_char=MathTex(r"\mathrm{O}",font_size=side5_mob.attributes.font_size,tex_template=mytemplate)
        side5_EtO_offset=LEFT*(side5_EtO_label.width/2-side5_O_char.width/2)
        side5_mob.add_atom(name="O2",direction=210*DEGREES,text=r"\mathrm{EtO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side5_EtO_offset)
        side5_mob.add_atom(name="C2",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side5_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C2")
        self.play(Create(side5_mob,run_time=0.6),
                  ShowText(text_from=text25,text_to=text26,sound="text26.mp3"))
        self.wait(4.58)

        #t27（音频 6.31 s）：酯会被氢氧根水解——HO- 进攻酯羰基，EtO- 离去，再脱质子得羧酸盐
        side5_C1_pos=np.array(side5_mob.atomic_clusters["C1"]["pos"])
        side5_HO_O_pos=side5_C1_pos+DOWN*side5_mob.attributes.length_global
        side5_HO_H_pos=side5_HO_O_pos+np.array([np.cos(210*DEGREES),np.sin(210*DEGREES),0])*side5_mob.attributes.length_global
        side5_HO_O_mob=AtomicCluster(text=r"\mathrm{O}",pos=side5_HO_O_pos,attributes=side5_mob.attributes)
        side5_HO_H_mob=AtomicCluster(text=r"\mathrm{H}",pos=side5_HO_H_pos,attributes=side5_mob.attributes)
        side5_mob.register_atom(name="HO",mobject=side5_HO_O_mob)
        side5_mob.register_atom(name="H3",mobject=side5_HO_H_mob,adjacency="HO",bond_type=BondType.NORMAL_BOND)
        side5_HO_H_bond=side5_mob.bond_lookup.between("HO","H3")
        side5_mob.add_charge(text="HO",pos=DR,charge_type=ChargeType.NEGATIVE)
        side5_HO_negative=side5_mob.charges["HO"]
        self.add(side5_HO_O_mob,side5_HO_H_mob,side5_HO_H_bond,side5_HO_negative)
        self.play(FadeIn(side5_HO_O_mob,run_time=0.4),FadeIn(side5_HO_H_mob,run_time=0.4),FadeIn(side5_HO_H_bond,run_time=0.4),FadeIn(side5_HO_negative,run_time=0.4),
                  ShowText(text_from=text26,text_to=text27,sound="text27.mp3"))

        #加成：HO- 的负电荷变成 O-C1 键，C1=O1 的一根线变成 O1 上的负电荷（四面体中间体）
        side5_O_C1_bond=side5_mob.build_bond(start="C1",end="HO",bond_type=BondType.NORMAL_BOND)
        side5_C1_O1_double=side5_mob.bond_lookup.between("C1","O1")
        side5_C1_O1_single=side5_mob.build_bond(start="C1",end="O1",bond_type=BondType.NORMAL_BOND)
        side5_O1_negative=side5_mob.build_charge(text="O1",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_addition=ElectronMigrationStep(
            replace=[(side5_HO_negative,side5_O_C1_bond),
                     (side5_C1_O1_double,VGroup(side5_C1_O1_single,side5_O1_negative))],
        )
        self.play(side5_mob.electron_migration(steps=[step_side_addition],run_time=0.55))

        #消除：O1 的负电荷与 C1-O1 单键恢复 C1=O1，C1-OEt 键的电子留成 EtO-
        side5_C1_O1_double2=side5_mob.build_bond(start="C1",end="O1",bond_type=BondType.DOUBLE_BOND)
        side5_C1_O2_bond=side5_mob.bond_lookup.between("C1","O2")
        side5_EtO_negative=side5_mob.build_charge(text="O2",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_elimination=ElectronMigrationStep(
            replace=[(VGroup(side5_C1_O1_single,side5_O1_negative),side5_C1_O1_double2),
                     (side5_C1_O2_bond,side5_EtO_negative)],
        )
        self.play(side5_mob.electron_migration(steps=[step_side_elimination],run_time=0.55))

        #EtO- 先移到 H（OH 旋转后所在位置）的左侧，给质子转移摆好位置
        side5_EtO_mob=side5_mob.atomic_clusters["O2"][Mobject]
        side5_C1_pos=np.array(side5_mob.atomic_clusters["C1"]["pos"])
        side5_H3_vec=np.array(side5_mob.atomic_clusters["H3"]["pos"])-side5_C1_pos
        side5_H3_final=side5_C1_pos+np.array([side5_H3_vec[0]*np.cos(-60*DEGREES)-side5_H3_vec[1]*np.sin(-60*DEGREES),
                                              side5_H3_vec[0]*np.sin(-60*DEGREES)+side5_H3_vec[1]*np.cos(-60*DEGREES),
                                              0])
        side5_EtO_target=side5_H3_final+LEFT*side5_mob.attributes.length_global
        side5_EtO_shift=side5_EtO_target-np.array(side5_mob.atomic_clusters["O2"]["pos"])
        self.play(side5_EtO_mob.animate.shift(side5_EtO_shift),
                  side5_EtO_negative.animate.shift(side5_EtO_shift),run_time=0.4)
        side5_mob.atomic_clusters["O2"]["pos"]=np.array(side5_mob.atomic_clusters["O2"]["pos"])+side5_EtO_shift

        #水解后的羧基碳仍是 sp2，把新上来的 OH 转到 210°，使三个键恢复 120°
        self.play(side5_mob.rotate_atoms(atom_names=["HO","H3"],center="C1",angle=-60*DEGREES,run_time=0.3))

        #羧酸脱质子：EtO- 的负电荷变成 EtO-H 键，O-H 键变成羧基 O 上的负电荷（得到 EtOH 和羧酸盐）
        side5_EtO_pos=np.array(side5_mob.atomic_clusters["O2"]["pos"])
        side5_H3_target=side5_EtO_pos+RIGHT*side5_mob.attributes.length_global
        side5_H3_current=np.array(side5_mob.atomic_clusters["H3"]["pos"])
        side5_EtO_H_bond=Bond(bond_type=BondType.NORMAL_BOND,
                              start=side5_EtO_pos,end=side5_H3_target,
                              start_edge=True,end_edge=True,
                              attributes=side5_mob.attributes,
                              atom1="O2",atom2="H3")
        side5_O_negative=side5_mob.build_charge(text="HO",pos=DR,charge_type=ChargeType.NEGATIVE)
        step_side_acid_deprotonation=ElectronMigrationStep(
            replace=[(side5_EtO_negative,side5_EtO_H_bond),
                     (side5_HO_H_bond,side5_O_negative)],
        )
        self.play(side5_HO_H_mob.animate.shift(side5_H3_target-side5_H3_current),
                  side5_mob.electron_migration(steps=[step_side_acid_deprotonation],run_time=0.7),
                  run_time=0.7)
        side5_mob.atomic_clusters["H3"]["pos"]=side5_H3_target
        self.wait(3.41)

        #t28（音频 3.86 s）：芳烃缺电子不足或卤代酯过量时——画出两分子 α-氯代乙酸乙酯，左边已经成了碳负离子
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text27 and mob not in VNS_mechanism.get_family()],run_time=0.4)

        #左边分子：酯羰基碳 C1、O1 向上、EtO 左下、α 碳 C2 右下（带 Cl1），C2 上带负电荷
        side6_mob=StructuralFormula(name="C1",pos=np.array([-1.2,0.6,0]),text=None)
        side6_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side6_mob.add_atom(name="O2",direction=210*DEGREES,text=r"\mathrm{EtO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side5_EtO_offset)
        side6_mob.add_atom(name="C2",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side6_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C2")
        side6_mob.add_charge(text="C2",pos=UR,charge_type=ChargeType.NEGATIVE_COORDINATE)
        side6_C2_negative=side6_mob.charges["C2"]
        #右边分子：被进攻的酯羰基碳 C4 在 C2 右上 30°；O3(150°)、EtO(270°)、CH2Cl 的碳 C5(30°) 互成 120°
        side6_C2_pos=np.array(side6_mob.atomic_clusters["C2"]["pos"])
        side6_C4_pos=side6_C2_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side6_mob.attributes.length_global
        side6_mob.atomic_clusters["C4"]={Mobject:None,"pos":side6_C4_pos,"adj":[],Bond:[]}
        side6_mob.add_atom(name="O3",direction=150*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C4",side=0)
        side6_mob.add_atom(name="O4",direction=270*DEGREES,text=r"\mathrm{EtO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side5_EtO_offset)
        side6_mob.add_atom(name="C5",direction=30*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C4")
        side6_mob.add_atom(name="Cl2",direction=330*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C5")
        self.play(Create(side6_mob,run_time=0.8),ShowText(text_from=text27,text_to=text28,sound="text28.mp3"))
        self.wait(2.66)

        #t29（音频 4.13 s）：碳负离子进攻另一分子酯的羰基——C2-C4 成键，C=O 变 C-O⁻
        side6_C2_C4_bond=side6_mob.build_bond(start="C2",end="C4",bond_type=BondType.NORMAL_BOND)
        side6_C4_O3_double=side6_mob.bond_lookup.between("C4","O3")
        side6_C4_O3_single=side6_mob.build_bond(start="C4",end="O3",bond_type=BondType.NORMAL_BOND)
        side6_O3_negative=side6_mob.build_charge(text="O3",pos=UL,charge_type=ChargeType.NEGATIVE)
        step_side_ester_attack=ElectronMigrationStep(
            replace=[(side6_C2_negative,side6_C2_C4_bond),
                     (side6_C4_O3_double,VGroup(side6_C4_O3_single,side6_O3_negative))],
        )
        self.play(side6_mob.electron_migration(steps=[step_side_ester_attack],run_time=1.2),
                  ShowText(text_from=text28,text_to=text29,sound="text29.mp3"))
        self.wait(2.93)

        #t30（音频 4.25 s）：Claisen 缩合——醇盐的 O- 变回 C=O，EtO- 带着电子离去，得 β-酮酸酯
        #缩合后 C4 变回 sp2，先把 O3 与 CH2Cl 转到 120° 的位置，并让 O 上的负电荷跟着 O3 一起动
        self.play(side6_mob.rotate_atoms(atom_names=["O3"],center="C4",angle=-60*DEGREES,run_time=0.35),
                  side6_mob.rotate_atoms(atom_names=["C5","Cl2"],center="C4",angle=-60*DEGREES,run_time=0.35),
                  ShowText(text_from=text29,text_to=text30,sound="text30.mp3"))
        side6_C4_O3_double2=side6_mob.build_bond(start="C4",end="O3",bond_type=BondType.DOUBLE_BOND)
        side6_C4_O4_bond=side6_mob.bond_lookup.between("C4","O4")
        side6_EtO_negative=side6_mob.build_charge(text="O4",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_claisen=ElectronMigrationStep(
            replace=[(VGroup(side6_O3_negative,side6_C4_O3_single),side6_C4_O3_double2),
                     (side6_C4_O4_bond,side6_EtO_negative)],
        )
        self.play(side6_mob.electron_migration(steps=[step_side_claisen],run_time=1.0))

        #EtO- 离去
        side6_EtO_mob=side6_mob.atomic_clusters["O4"][Mobject]
        side6_EtO_shift=DOWN*1.1
        self.play(side6_EtO_mob.animate.shift(side6_EtO_shift),
                  side6_EtO_negative.animate.shift(side6_EtO_shift),run_time=0.4)
        side6_mob.atomic_clusters["O4"]["pos"]=np.array(side6_mob.atomic_clusters["O4"]["pos"])+side6_EtO_shift
        self.wait(2.5)

        #t31（音频 3.94 s）：也可能走 Darzens 途径——同一加合物的醇盐进攻 CH2Cl，关环得到环氧酸酯
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text30 and mob not in VNS_mechanism.get_family()],run_time=0.4)

        #重建加合物（与 t29 结束时相同）：两分子酯以 C2-C4 相连，C4 上是 O3⁻、OEt 和 CH2Cl
        side7_mob=StructuralFormula(name="C1",pos=np.array([-1.2,0.6,0]),text=None)
        side7_mob.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="C1",side=0)
        side7_mob.add_atom(name="O2",direction=210*DEGREES,text=r"\mathrm{EtO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1",text_offset=side5_EtO_offset)
        side7_mob.add_atom(name="C2",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side7_mob.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C2")
        side7_C2_pos=np.array(side7_mob.atomic_clusters["C2"]["pos"])
        side7_C4_pos=side7_C2_pos+np.array([np.cos(30*DEGREES),np.sin(30*DEGREES),0])*side7_mob.attributes.length_global
        side7_mob.atomic_clusters["C4"]={Mobject:None,"pos":side7_C4_pos,"adj":[],Bond:[]}
        side7_mob.add_atom(name="O3",direction=150*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4")
        side7_mob.add_atom(name="O4",direction=270*DEGREES,text=r"\mathrm{EtO}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C4",text_offset=side5_EtO_offset)
        side7_mob.add_atom(name="C5",direction=30*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C4")
        side7_mob.add_atom(name="Cl2",direction=330*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C5")
        side7_mob.add_bond(start="C2",end="C4",bond_type=BondType.NORMAL_BOND)
        side7_mob.add_charge(text="O3",pos=UR,charge_type=ChargeType.NEGATIVE)
        side7_O3_negative=side7_mob.charges["O3"]
        self.play(Create(side7_mob,run_time=0.6),ShowText(text_from=text30,text_to=text31,sound="text31.mp3"))

        #关环前把 O3 绕 C4 顺时针转 60°（150°→90°，负电荷跟着 O 一起转），与 C5 成 60°（三元环键角），再迁移电子
        #转位后 C4 上的 O3(90°)、C5(30°)、C2(210°)、O4(270°) 两两相对（O3–C4–O4 竖线、C5–C4–C2 斜线），呈 X 形
        self.play(side7_mob.rotate_atoms(atom_names=["O3"],center="C4",angle=-60*DEGREES,run_time=0.3))
        side7_O3_C5_bond=side7_mob.build_bond(start="O3",end="C5",bond_type=BondType.NORMAL_BOND)
        side7_C5_Cl2_bond=side7_mob.bond_lookup.between("C5","Cl2")
        side7_Cl2_negative=side7_mob.build_charge(text="Cl2",pos=UR,charge_type=ChargeType.NEGATIVE)
        step_side_ester_darzens=ElectronMigrationStep(
            replace=[(side7_O3_negative,side7_O3_C5_bond),
                     (side7_C5_Cl2_bond,side7_Cl2_negative)],
        )
        self.play(side7_mob.electron_migration(steps=[step_side_ester_darzens],run_time=0.8))

        #Cl- 离去
        side7_Cl2_mob=side7_mob.atomic_clusters["Cl2"][Mobject]
        self.play(FadeOut(side7_Cl2_mob,side7_Cl2_negative),run_time=0.3)
        side7_mob.remove(side7_Cl2_mob,side7_Cl2_negative)
        side7_mob.charges.pop("Cl2",None)
        self.wait(1.54)

        #t32（音频 6.84 s）：结论——磺酰基、氰基、膦酸酯这些吸电子基更干净，更适合 VNS
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob is not text31 and mob not in VNS_mechanism.get_family()],run_time=0.5)
        #三种试剂画成结构式：Cl-CH2-SO2-Ph、Cl-CH2-C≡N、Cl-CH2-P(=O)(OEt)2
        side8_one=StructuralFormula(name="C1",pos=ORIGIN,text=None)
        side8_one.add_atom(name="Cl1",direction=210*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side8_one.add_atom(name="S1",direction=330*DEGREES,text=r"\mathrm{S}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side8_one.add_atom(name="O1",direction=60*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        side8_one.add_atom(name="O2",direction=240*DEGREES,text=r"\mathrm{O}",
                           bond_type=BondType.DOUBLE_BOND,adjacency="S1",side=0)
        #Ph 是较宽的原子团符号，标签沿键方向外移，避免键与文字重合
        side8_one.add_atom(name="Ph1",direction=330*DEGREES,text=r"\mathrm{Ph}",
                           bond_type=BondType.NORMAL_BOND,adjacency="S1",
                           text_offset=0.15*np.array([np.cos(330*DEGREES),np.sin(330*DEGREES),0]))
        #氰基：C1-C2≡N 共线（sp 碳 180°），C1 处 Cl 与 C2 成 120°
        side8_two=StructuralFormula(name="C1",pos=ORIGIN,text=None)
        side8_two.add_atom(name="Cl1",direction=210*DEGREES,text=r"\mathrm{Cl}",
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side8_two.add_atom(name="C2",direction=330*DEGREES,text=None,
                           bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side8_two.add_atom(name="N1",direction=330*DEGREES,text=r"\mathrm{N}",
                           bond_type=BondType.TRIPLE_BOND,adjacency="C2")
        #膦酸酯：P 的四个键按 120°/60°/60°/120° 排布（O=P 向上），两个 OEt 标签让 O 落在锚点上
        side8_three=StructuralFormula(name="P1",pos=ORIGIN,text=r"\mathrm{P}")
        side8_OEt_label=MathTex(r"\mathrm{OEt}",font_size=side8_three.attributes.font_size,tex_template=mytemplate)
        side8_O_char=MathTex(r"\mathrm{O}",font_size=side8_three.attributes.font_size,tex_template=mytemplate)
        side8_OEt_offset=RIGHT*(side8_OEt_label.width/2-side8_O_char.width/2)
        side8_three.add_atom(name="O1",direction=90*DEGREES,text=r"\mathrm{O}",
                             bond_type=BondType.DOUBLE_BOND,adjacency="P1",side=0)
        side8_three.add_atom(name="C1",direction=210*DEGREES,text=None,
                             bond_type=BondType.NORMAL_BOND,adjacency="P1")
        side8_three.add_atom(name="Cl1",direction=270*DEGREES,text=r"\mathrm{Cl}",
                             bond_type=BondType.NORMAL_BOND,adjacency="C1")
        side8_three.add_atom(name="O2",direction=270*DEGREES,text=r"\mathrm{OEt}",
                             bond_type=BondType.NORMAL_BOND,adjacency="P1",text_offset=side8_OEt_offset)
        side8_three.add_atom(name="O3",direction=330*DEGREES,text=r"\mathrm{OEt}",
                             bond_type=BondType.NORMAL_BOND,adjacency="P1",text_offset=side8_OEt_offset)
        side8_group=VGroup(side8_one,side8_two,side8_three).arrange(RIGHT,buff=0.9).move_to(ORIGIN)
        self.play(FadeIn(side8_group,run_time=0.8),ShowText(text_from=text31,text_to=text32,sound="text32.mp3"))
        self.wait(5.34)

        #收尾：画面上的对象一起淡出
        self.play(*[FadeOut(mob) for mob in self.mobjects],run_time=0.5)
