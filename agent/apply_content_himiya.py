#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Наполнение «Химия» ответами, пояснениями, темами + восстановление формул (LaTeX).
См. agent/TZ_AGENT.md. Сверено с docs/30_химия_тест.pdf."""
import json
from pathlib import Path

OUT = Path("src/data/himiya.json")

# Темы
TOPICS = [
    {"id": "atom_pz", "title": "Строение атома и периодический закон"},
    {"id": "svyaz", "title": "Химическая связь и строение вещества"},
    {"id": "klassy", "title": "Классы неорганических веществ и их свойства"},
    {"id": "reakcii", "title": "Химические реакции. Скорость и равновесие"},
    {"id": "rastvory", "title": "Растворы, электролиты, ОВР, электролиз"},
    {"id": "metally", "title": "Металлы, неметаллы и их получение"},
    {"id": "raschety", "title": "Расчётные задачи и химия в жизни"},
]

# id -> dict(question?, options?, topic, answer, explanation, needs_review)
# Поля question/options указываются ТОЛЬКО если нужно исправить формулу.
C = {
 "him-001": dict(
    question=r"Состав ядра атома $\mathrm{{}^{55}Mn}$:",
    options=[r"$25p,\ 55n$", r"$25p,\ 30n$", r"$25p,\ 30\bar{e}$", r"$55p,\ 25n$"],
    topic="atom_pz", answer=1, needs_review=False,
    explanation=r"Число протонов в ядре равно порядковому номеру элемента. Марганец $\mathrm{Mn}$ имеет номер 25, значит в ядре 25 протонов. Число нейтронов = массовое число минус число протонов: $55-25=30$. Значит ядро содержит $25p$ и $30n$. Электроны ($\bar{e}$) в состав ядра не входят."),
 "him-002": dict(
    question=r"Состав ядра атома селена $\mathrm{{}^{79}Se}$:",
    options=[r"$34p,\ 45n$", r"$79p,\ 34n$", r"$34p,\ 79\bar{e}$", r"$34p,\ 79n$"],
    topic="atom_pz", answer=0, needs_review=False,
    explanation=r"Селен $\mathrm{Se}$ имеет порядковый номер 34, поэтому в ядре 34 протона. Число нейтронов = массовое число минус число протонов: $79-34=45$. Итак, ядро содержит $34p$ и $45n$."),
 "him-003": dict(
    options=[r"$1\bar{e}$", r"$2\bar{e}$", r"$3\bar{e}$", r"$4\bar{e}$"],
    topic="atom_pz", answer=1, needs_review=False,
    explanation=r"На каждой орбитали по принципу Паули может находиться не более 2 электронов с противоположными спинами. $s$-подуровень состоит из одной орбитали, значит максимально вмещает $2\bar{e}$."),
 "him-004": dict(
    options=[r"$1\bar{e}$", r"$2\bar{e}$", r"$6\bar{e}$", r"$4\bar{e}$"],
    topic="atom_pz", answer=2, needs_review=False,
    explanation=r"$p$-подуровень состоит из трёх орбиталей ($p_x, p_y, p_z$), на каждой по 2 электрона. Максимум: $3\times2=6\bar{e}$."),
 "him-005": dict(
    options=[r"$2s^2 2p^2$", r"$3s^2 3p^2$", r"$4s^2 4p^2$", r"$2s^2 2p^4$"],
    topic="atom_pz", answer=1, needs_review=False,
    explanation=r"Кремний $\mathrm{Si}$ (№14) находится в 3-м периоде, поэтому его валентные электроны на третьем энергетическом уровне. Конфигурация внешнего слоя: $3s^2 3p^2$ (всего 4 валентных электрона, IV группа)."),
 "him-006": dict(
    options=[r"$2s^2 2p^2$", r"$3s^2 3p^2$", r"$4s^2 4p^3$", r"$2s^2 2p^4$"],
    topic="atom_pz", answer=2, needs_review=False,
    explanation=r"Мышьяк $\mathrm{As}$ (№33) расположен в 4-м периоде, V группе. Его валентные электроны: $4s^2 4p^3$ (всего 5 валентных электронов)."),
 "him-007": dict(
    options=[r"$\mathrm{Na}\rightarrow\mathrm{Mg}\rightarrow\mathrm{Al}$",
             r"$\mathrm{Sr}\rightarrow\mathrm{Ca}\rightarrow\mathrm{K}$",
             r"$\mathrm{Ca}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Rb}$",
             r"$\mathrm{Ba}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Ca}$"],
    topic="atom_pz", answer=2, needs_review=False,
    explanation=r"Металлические свойства усиливаются вниз по группе и влево по периоду (растёт радиус атома, легче отдаются электроны). В ряду $\mathrm{Ca}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Rb}$ происходит переход вниз (Ca→Sr) и влево (Sr→Rb), поэтому металлические свойства последовательно усиливаются."),
 "him-008": dict(
    options=[r"$\mathrm{Na}\rightarrow\mathrm{Mg}\rightarrow\mathrm{Cs}$",
             r"$\mathrm{Se}\rightarrow\mathrm{C}\rightarrow\mathrm{K}$",
             r"$\mathrm{Ca}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Rb}$",
             r"$\mathrm{Si}\rightarrow\mathrm{P}\rightarrow\mathrm{Cl}$"],
    topic="atom_pz", answer=3, needs_review=False,
    explanation=r"Неметаллические свойства усиливаются вправо по периоду и вверх по группе. В ряду $\mathrm{Si}\rightarrow\mathrm{P}\rightarrow\mathrm{Cl}$ элементы идут по 3-му периоду слева направо, поэтому неметаллические свойства последовательно возрастают."),
 "him-009": dict(
    options=[r"$\mathrm{H_2SO_4}\rightarrow\mathrm{HClO_4}$",
             r"$\mathrm{HClO_4}\rightarrow\mathrm{H_2SO_4}$",
             r"$\mathrm{H_3PO_4}\rightarrow\mathrm{H_3AsO_4}$",
             r"$\mathrm{HClO_4}\rightarrow\mathrm{HBrO_4}$"],
    topic="atom_pz", answer=0, needs_review=False,
    explanation=r"Кислотные свойства высших гидроксидов усиливаются с ростом неметаллических свойств элемента (вправо по периоду). Хлор правее серы, поэтому $\mathrm{HClO_4}$ сильнее $\mathrm{H_2SO_4}$. Значит усиление: $\mathrm{H_2SO_4}\rightarrow\mathrm{HClO_4}$."),
 "him-010": dict(
    options=[r"$\mathrm{RbOH}\rightarrow\mathrm{LiOH}$",
             r"$\mathrm{Ca(OH)_2}\rightarrow\mathrm{Mg(OH)_2}$",
             r"$\mathrm{NaOH}\rightarrow\mathrm{RbOH}$",
             r"$\mathrm{NaOH}\rightarrow\mathrm{Al(OH)_3}$"],
    topic="atom_pz", answer=2, needs_review=False,
    explanation=r"Основные свойства гидроксидов усиливаются с ростом металлических свойств элемента (вниз по группе). Рубидий ниже натрия, поэтому $\mathrm{RbOH}$ — более сильное основание, чем $\mathrm{NaOH}$. Усиление: $\mathrm{NaOH}\rightarrow\mathrm{RbOH}$."),
 "him-011": dict(
    topic="svyaz", answer=2, needs_review=False,
    explanation=r"Ионная связь образуется между типичным металлом и типичным неметаллом (большая разница электроотрицательностей, электрон полностью переходит к неметаллу). Натрий — металл, хлор — неметалл: $\mathrm{Na^+Cl^-}$ — типичное ионное соединение."),
 "him-012": dict(
    topic="svyaz", answer=0, needs_review=False,
    explanation=r"Ковалентная полярная связь образуется между атомами разных неметаллов (электроотрицательности различаются, но электрон не отдаётся полностью). Сера и углерод — два неметалла, поэтому связь ковалентная полярная (например, в $\mathrm{CS_2}$)."),
 "him-013": dict(
    topic="svyaz", answer=1, needs_review=False,
    explanation=r"Ковалентная неполярная связь образуется между атомами одного и того же неметалла (электроотрицательности равны). Это связь между атомами водорода в молекуле $\mathrm{H_2}$."),
 "him-014": dict(
    topic="svyaz", answer=2, needs_review=False,
    explanation=r"Металлическая связь образуется между атомами металлов за счёт обобществлённых свободных электронов («электронного газа»). Калий $\mathrm{K}$ — металл, поэтому между его атомами металлическая связь."),
 "him-015": dict(
    options=[r"$\mathrm{HCl}$", r"$\mathrm{NH_3}$", r"$\mathrm{P_4}$", r"$\mathrm{HI}$"],
    topic="svyaz", answer=1, needs_review=False,
    explanation=r"Водородная связь возникает между молекулами, где водород связан с сильно электроотрицательным атомом — $\mathrm{F}$, $\mathrm{O}$ или $\mathrm{N}$. В аммиаке $\mathrm{NH_3}$ водород связан с азотом, поэтому между молекулами образуются водородные связи."),
 "him-016": dict(
    options=[r"$\mathrm{Na}\rightarrow\mathrm{Al}\rightarrow\mathrm{S}$",
             r"$\mathrm{Sr}\rightarrow\mathrm{Ca}\rightarrow\mathrm{K}$",
             r"$\mathrm{Ca}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Rb}$",
             r"$\mathrm{Ba}\rightarrow\mathrm{Sr}\rightarrow\mathrm{Cs}$"],
    topic="atom_pz", answer=0, needs_review=False,
    explanation=r"Электроотрицательность растёт вправо по периоду и вверх по группе. В ряду $\mathrm{Na}\rightarrow\mathrm{Al}\rightarrow\mathrm{S}$ элементы идут по 3-му периоду слева направо, поэтому электроотрицательность последовательно увеличивается."),
 "him-017": dict(
    topic="svyaz", answer=3, needs_review=False,
    explanation=r"При диссоциации считаем число образующихся ионов. Фосфат натрия: $\mathrm{Na_3PO_4}\rightarrow 3\mathrm{Na^+}+\mathrm{PO_4^{3-}}$ — это 4 иона. У сульфата алюминия $\mathrm{Al_2(SO_4)_3}$ ионов 5, у бромида натрия 2, у сульфата магния 2."),
 "him-018": dict(
    options=[r"$\mathrm{NaCl}$", r"$\mathrm{SiO_2}$", r"$\mathrm{H_2O}$", r"$\mathrm{C}$"],
    topic="svyaz", answer=2, needs_review=False,
    explanation=r"Молекулярное строение имеют вещества, состоящие из отдельных молекул (обычно ковалентные летучие соединения). Вода $\mathrm{H_2O}$ состоит из молекул. $\mathrm{NaCl}$ — ионная решётка, $\mathrm{SiO_2}$ и алмаз $\mathrm{C}$ — атомные кристаллы (немолекулярные)."),
 "him-019": dict(
    options=[r"$\mathrm{Cl_2}$", r"$\mathrm{SiO_2}$", r"$\mathrm{H_2O}$", r"$\mathrm{CO_2}$"],
    topic="svyaz", answer=1, needs_review=False,
    explanation=r"Немолекулярное (атомное) строение имеет оксид кремния $\mathrm{SiO_2}$ — это атомная кристаллическая решётка (кварц), очень твёрдое и тугоплавкое вещество. $\mathrm{Cl_2}$, $\mathrm{H_2O}$, $\mathrm{CO_2}$ — молекулярные вещества."),
 "him-020": dict(
    topic="svyaz", answer=1, needs_review=False,
    explanation=r"Дисперсные системы — неоднородные смеси, где частицы одного вещества распределены в среде другого. Туман (жидкость в газе) и молоко (эмульсия жира в воде) — типичные дисперсные системы. Истинные растворы (соли, кислоты, спирта, сахара) однородны и дисперсными системами не считаются."),
 "him-021": dict(
    topic="svyaz", answer=3, needs_review=False,
    explanation=r"Если в газовой среде распределены частицы жидкости — это аэрозоль (например, туман, спрей). Пена — газ в жидкости, эмульсия — жидкость в жидкости, золь — твёрдые частицы в жидкости."),
 "him-022": dict(
    topic="svyaz", answer=1, needs_review=False,
    explanation=r"Истинный раствор однороден, частицы растворённого вещества имеют размер ионов или молекул и не оседают. Соляная кислота — истинный раствор $\mathrm{HCl}$ в воде. Кровь, молоко и речной ил — дисперсные (взвеси/эмульсии)."),
 # --- Классы неорганических веществ ---
 "him-023": dict(
    topic="raschety", answer=1, needs_review=False,
    explanation=r"Массовая доля растворённого вещества: $\omega=\dfrac{m_{\text{в-ва}}}{m_{\text{р-ра}}}\cdot100\%$. Масса раствора $=10+190=200$ г. $\omega=\dfrac{10}{200}\cdot100\%=5\%$."),
 "him-024": dict(
    options=[r"$\mathrm{MgO}$", r"$\mathrm{CO}$", r"$\mathrm{SO_2}$", r"$\mathrm{Al_2O_3}$"],
    topic="klassy", answer=1, needs_review=False,
    explanation=r"Несолеобразующие оксиды не образуют ни кислот, ни оснований и не дают солей. К ним относится угарный газ $\mathrm{CO}$ (а также $\mathrm{NO}$, $\mathrm{N_2O}$). $\mathrm{MgO}$ — основный, $\mathrm{SO_2}$ — кислотный, $\mathrm{Al_2O_3}$ — амфотерный."),
 "him-025": dict(
    options=[r"$\mathrm{MgO}$", r"$\mathrm{CO_2}$", r"$\mathrm{SO_3}$", r"$\mathrm{Al_2O_3}$"],
    topic="klassy", answer=0, needs_review=False,
    explanation=r"Основные оксиды образуют типичные металлы; им соответствуют основания. $\mathrm{MgO}$ — основный оксид (ему отвечает основание $\mathrm{Mg(OH)_2}$). $\mathrm{CO_2}$ и $\mathrm{SO_3}$ — кислотные, $\mathrm{Al_2O_3}$ — амфотерный."),
 "him-026": dict(
    topic="klassy", answer=0, needs_review=False,
    explanation=r"Амфотерные гидроксиды реагируют и с кислотами, и со щелочами. $\mathrm{Zn(OH)_2}$, $\mathrm{Al(OH)_3}$, $\mathrm{Fe(OH)_3}$ амфотерны, а гидроксид магния $\mathrm{Mg(OH)_2}$ — типичное основание (амфотерным НЕ является)."),
 "him-027": dict(
    options=[r"$\mathrm{Na_2SO_4}$", r"$\mathrm{H_2S}$", r"$\mathrm{H_2SO_4}$", r"$\mathrm{HNO_3}$"],
    topic="klassy", answer=2, needs_review=False,
    explanation=r"Двухосновная — кислота с двумя атомами водорода, кислородсодержащая — с кислородом в составе. $\mathrm{H_2SO_4}$ имеет 2 атома H и кислород. $\mathrm{H_2S}$ двухосновная, но бескислородная; $\mathrm{HNO_3}$ одноосновная; $\mathrm{Na_2SO_4}$ — соль."),
 "him-028": dict(
    options=[r"$\mathrm{Na_2S}$", r"$\mathrm{K_2SO_3}$", r"$\mathrm{H_2SO_4}$", r"$\mathrm{CaCO_3}$"],
    topic="klassy", answer=3, needs_review=False,
    explanation=r"Соли угольной кислоты $\mathrm{H_2CO_3}$ называются карбонатами и содержат кислотный остаток $\mathrm{CO_3^{2-}}$. Это карбонат кальция $\mathrm{CaCO_3}$ (мел, мрамор)."),
 "him-029": dict(
    topic="klassy", answer=2, needs_review=False,
    explanation=r"Сильная азотная кислота вытесняет более слабую и летучую угольную из её солей: $2\mathrm{HNO_3}+\mathrm{Na_2CO_3}\rightarrow2\mathrm{NaNO_3}+\mathrm{H_2O}+\mathrm{CO_2}\uparrow$. С другими кислотами и кислотным оксидом $\mathrm{CO_2}$ азотная кислота не реагирует."),
 "him-030": dict(
    options=[r"$\mathrm{Na_2S}$", r"$\mathrm{K_2SO_3}$", r"$\mathrm{H_2SO_4}$", r"$\mathrm{CaCO_3}$"],
    topic="klassy", answer=2, needs_review=False,
    explanation=r"Основание реагирует с кислотой (реакция нейтрализации). Гидроксид магния — основание, поэтому реагирует с серной кислотой: $\mathrm{Mg(OH)_2}+\mathrm{H_2SO_4}\rightarrow\mathrm{MgSO_4}+2\mathrm{H_2O}$."),
 "him-031": dict(
    options=[r"$\mathrm{Na_2SO_4}$", r"$\mathrm{MgO}$", r"$\mathrm{K_2S}$", r"$\mathrm{HNO_3}$"],
    topic="klassy", answer=3, needs_review=False,
    explanation=r"Оксид натрия $\mathrm{Na_2O}$ — основный оксид, поэтому реагирует с кислотой: $\mathrm{Na_2O}+2\mathrm{HNO_3}\rightarrow2\mathrm{NaNO_3}+\mathrm{H_2O}$. С солями и другим основным оксидом ($\mathrm{MgO}$) он не реагирует."),
 "him-032": dict(
    options=[r"$\mathrm{H_2SO_4}$", r"$\mathrm{MgO}$", r"$\mathrm{H_2O}$", r"$\mathrm{Na_2O}$"],
    topic="klassy", answer=0, needs_review=False,
    explanation=r"$\mathrm{SO_3}$ — кислотный оксид, реагирует с водой, основными оксидами ($\mathrm{MgO}$, $\mathrm{Na_2O}$) и основаниями. Но с серной кислотой $\mathrm{H_2SO_4}$ (которой он сам и соответствует) он не реагирует — кислотный оксид не реагирует со «своей» кислотой."),
 # --- Химические реакции ---
 "him-033": dict(
    topic="reakcii", answer=1, needs_review=False,
    explanation=r"Реакция простого вещества со сложным, при которой атомы простого вещества замещают атомы в сложном, — это реакция замещения: $\mathrm{Fe}+2\mathrm{HCl}\rightarrow\mathrm{FeCl_2}+\mathrm{H_2}\uparrow$. Железо вытесняет водород."),
 "him-034": dict(
    question=r"Дайте характеристику реакции $\mathrm{N_2}+3\mathrm{H_2}\rightarrow2\mathrm{NH_3}+Q$",
    topic="reakcii", answer=1, needs_review=True,
    explanation=r"Из двух простых веществ образуется одно сложное — это реакция соединения. Одновременно она экзотермическая (есть $+Q$) и окислительно-восстановительная (меняются степени окисления). Поскольку вопрос требует один ответ, наиболее точная классификация по типу — реакция соединения; помечено для проверки учителем, т.к. варианты В и Г тоже верны."),
 "him-035": dict(
    topic="reakcii", answer=1, needs_review=False,
    explanation=r"На скорость реакции влияют концентрация исходных веществ, температура, давление (для газов), катализатор, площадь поверхности. Концентрация продуктов реакции на скорость прямой реакции не влияет."),
 "him-036": dict(
    question=r"В системе $\mathrm{CO_2}+\mathrm{C}\rightleftarrows2\mathrm{CO}-Q$ химическое равновесие смещается в сторону образования продуктов реакции при:",
    topic="reakcii", answer=0, needs_review=False,
    explanation=r"По принципу Ле Шателье для эндотермической реакции ($-Q$) повышение температуры смещает равновесие в сторону продуктов (вправо), поскольку прямая реакция идёт с поглощением тепла. Понижение концентрации $\mathrm{CO_2}$ смещало бы равновесие влево."),
 "him-037": dict(
    question=r"В системе $2\mathrm{H_2}+\mathrm{O_2}\rightleftarrows2\mathrm{H_2O}+Q$ химическое равновесие смещается в сторону исходных веществ реакции при:",
    topic="reakcii", answer=3, needs_review=False,
    explanation=r"Добавление продукта реакции (воды) смещает равновесие влево, в сторону исходных веществ (принцип Ле Шателье). Понижение температуры, повышение давления и понижение концентрации воды, наоборот, смещали бы равновесие вправо."),
 # --- Растворы, электролиты, ОВР, электролиз ---
 "him-038": dict(
    options=[r"$\mathrm{Al^{3+}}$ и $\mathrm{OH^-}$", r"$\mathrm{K^+}$ и $\mathrm{Cl^-}$",
             r"$\mathrm{H^+}$ и $\mathrm{OH^-}$", r"$\mathrm{Fe^{3+}}$ и $\mathrm{OH^-}$"],
    topic="rastvory", answer=1, needs_review=False,
    explanation=r"Ионы сосуществуют в растворе, если не образуют осадка, газа или слабого электролита. $\mathrm{K^+}$ и $\mathrm{Cl^-}$ дают растворимый $\mathrm{KCl}$ и спокойно сосуществуют. $\mathrm{Al^{3+}}$ и $\mathrm{Fe^{3+}}$ с $\mathrm{OH^-}$ дают осадок, а $\mathrm{H^+}$ с $\mathrm{OH^-}$ — слабый электролит $\mathrm{H_2O}$."),
 "him-039": dict(
    options=[r"$\mathrm{H_2SO_4}$", r"$\mathrm{MgCl_2}$", r"$\mathrm{H_2O}$", r"$\mathrm{Na_2SO_4}$"],
    topic="rastvory", answer=2, needs_review=False,
    explanation=r"Слабые электролиты диссоциируют на ионы лишь частично. Вода $\mathrm{H_2O}$ — слабый электролит ($\mathrm{H_2O}\rightleftarrows\mathrm{H^+}+\mathrm{OH^-}$). $\mathrm{H_2SO_4}$, $\mathrm{MgCl_2}$, $\mathrm{Na_2SO_4}$ — сильные."),
 "him-040": dict(
    options=[r"$\mathrm{H_2SO_4}$", r"$\mathrm{HF}$", r"$\mathrm{H_2O}$", r"$\mathrm{NH_3\cdot H_2O}$"],
    topic="rastvory", answer=0, needs_review=False,
    explanation=r"Сильные электролиты в растворе диссоциируют практически полностью. Серная кислота $\mathrm{H_2SO_4}$ — сильный электролит. $\mathrm{HF}$, $\mathrm{H_2O}$ и гидрат аммиака $\mathrm{NH_3\cdot H_2O}$ — слабые."),
 "him-041": dict(
    topic="rastvory", answer=1, needs_review=False,
    explanation=r"$\mathrm{pH}>7$ соответствует щелочной среде (избыток $\mathrm{OH^-}$). Раствор гидроксида натрия $\mathrm{NaOH}$ — щёлочь, его $\mathrm{pH}>7$. Сульфат натрия даёт нейтральную среду, соляная кислота и нитрат серебра — кислую."),
 "him-042": dict(
    topic="rastvory", answer=2, needs_review=False,
    explanation=r"$\mathrm{pH}<7$ соответствует кислой среде (избыток $\mathrm{H^+}$). Раствор соляной кислоты $\mathrm{HCl}$ имеет $\mathrm{pH}<7$. (Нитрат серебра тоже даёт слабокислую среду из-за гидролиза, но яркий пример кислоты — $\mathrm{HCl}$.)"),
 "him-043": dict(
    options=[r"$\mathrm{Mn^{+7}}\rightarrow\mathrm{Mn^{+2}}$", r"$\mathrm{Cr^{+3}}\rightarrow\mathrm{Cr^{+6}}$",
             r"$\mathrm{S^{+6}}\rightarrow\mathrm{S^{+4}}$", r"$\mathrm{Mg^{+2}}\rightarrow\mathrm{Mg^{0}}$"],
    topic="rastvory", answer=1, needs_review=False,
    explanation=r"Окисление — это отдача электронов, при которой степень окисления повышается. $\mathrm{Cr^{+3}}\rightarrow\mathrm{Cr^{+6}}$ — степень растёт, значит это окисление. В остальных схемах степень окисления понижается (восстановление)."),
 "him-044": dict(
    options=[r"$\mathrm{Mn^{+7}}\rightarrow\mathrm{Mn^{+2}}$", r"$\mathrm{Cr^{+2}}\rightarrow\mathrm{Cr^{+3}}$",
             r"$\mathrm{S^{0}}\rightarrow\mathrm{S^{+4}}$", r"$\mathrm{Mg^{0}}\rightarrow\mathrm{Mn^{+2}}$"],
    topic="rastvory", answer=0, needs_review=False,
    explanation=r"Восстановление — это присоединение электронов, при котором степень окисления понижается. $\mathrm{Mn^{+7}}\rightarrow\mathrm{Mn^{+2}}$ — степень падает, значит это восстановление. В остальных схемах степень растёт (окисление)."),
 "him-045": dict(
    options=[r"$\mathrm{S^{0}}$", r"$\mathrm{N^{-3}}$", r"$\mathrm{Mn^{+7}}$", r"$\mathrm{Fe^{+2}}$"],
    topic="rastvory", answer=2, needs_review=False,
    explanation=r"Только окислителем может быть элемент в высшей степени окисления — он способен лишь понижать её (принимать электроны). У марганца высшая степень $+7$ ($\mathrm{Mn^{+7}}$), поэтому он только окислитель."),
 "him-046": dict(
    options=[r"$\mathrm{S^{0}}$", r"$\mathrm{N^{-3}}$", r"$\mathrm{Mn^{+7}}$", r"$\mathrm{Fe^{+2}}$"],
    topic="rastvory", answer=1, needs_review=False,
    explanation=r"Только восстановителем может быть элемент в низшей степени окисления — он способен лишь повышать её (отдавать электроны). У азота низшая степень $-3$ ($\mathrm{N^{-3}}$), поэтому он только восстановитель."),
 # --- Металлы и неметаллы ---
 "him-047": dict(
    options=[r"$\mathrm{As, K, P}$", r"$\mathrm{S, As, Se}$", r"$\mathrm{Mg, Na, Mn}$", r"$\mathrm{N, P, Cr}$"],
    topic="metally", answer=1, needs_review=False,
    explanation=r"Нужно выбрать ряд из одних неметаллов. $\mathrm{S}$ (сера), $\mathrm{As}$ (мышьяк), $\mathrm{Se}$ (селен) — все неметаллы. В других рядах есть металлы: $\mathrm{K}$, $\mathrm{Mg}$, $\mathrm{Na}$, $\mathrm{Mn}$, $\mathrm{Cr}$."),
 "him-048": dict(
    options=[r"$\mathrm{As, K, P}$", r"$\mathrm{S, As, Se}$", r"$\mathrm{Mg, Na, Mn}$", r"$\mathrm{N, P, Cr}$"],
    topic="metally", answer=2, needs_review=False,
    explanation=r"Нужно выбрать ряд из одних металлов. $\mathrm{Mg}$ (магний), $\mathrm{Na}$ (натрий), $\mathrm{Mn}$ (марганец) — все металлы. В остальных рядах есть неметаллы."),
 "him-049": dict(
    topic="metally", answer=3, needs_review=True,
    explanation=r"Аллотропные модификации углерода — простые вещества из атомов одного элемента C: алмаз, графит, карбин, фуллерены. И алмаз (вариант Б), и графит (вариант Г) — модификации углерода. Карборунд $\mathrm{SiC}$ и кварц $\mathrm{SiO_2}$ — сложные вещества. Так как в задании два верных варианта (алмаз и графит), помечено для проверки учителем."),
 "him-050": dict(
    options=[r"$\mathrm{H_2SO_4}$ и $\mathrm{MgCl_2}$", r"$\mathrm{Mg}$ и $\mathrm{H_2}$",
             r"$\mathrm{H_2O}$ и $\mathrm{Na}$", r"$\mathrm{Na_2SO_4}$ и $\mathrm{O_2}$"],
    topic="metally", answer=1, needs_review=False,
    explanation=r"Хлор и сера — активные неметаллы, реагируют с металлами и водородом. С каждым из веществ ряда $\mathrm{Mg}$ и $\mathrm{H_2}$: $\mathrm{Mg}+\mathrm{Cl_2}\rightarrow\mathrm{MgCl_2}$, $\mathrm{H_2}+\mathrm{S}\rightarrow\mathrm{H_2S}$ и т.д. С солями и $\mathrm{O_2}$ они так не взаимодействуют."),
 "him-051": dict(
    options=[r"$\mathrm{H_2SO_4}$ и $\mathrm{MgCl_2}$", r"$\mathrm{MgO}$ и $\mathrm{Al(OH)_3}$",
             r"$\mathrm{H_2O}$ и $\mathrm{Na}$", r"$\mathrm{Na_2SO_4}$ и $\mathrm{O_2}$"],
    topic="klassy", answer=1, needs_review=False,
    explanation=r"$\mathrm{SO_3}$ — кислотный оксид, а $\mathrm{H_2SO_4}$ — кислота; оба реагируют с основными и амфотерными соединениями. С $\mathrm{MgO}$ (основный оксид) и $\mathrm{Al(OH)_3}$ (амфотерный гидроксид) реакции идут: $\mathrm{SO_3}+\mathrm{MgO}\rightarrow\mathrm{MgSO_4}$, $2\mathrm{Al(OH)_3}+3\mathrm{H_2SO_4}\rightarrow\mathrm{Al_2(SO_4)_3}+6\mathrm{H_2O}$."),
 "him-052": dict(
    topic="metally", answer=2, needs_review=False,
    explanation=r"Нужно найти НЕверное утверждение. Хлор для получения чистых металлов не используют — наоборот, металлы получают восстановлением. Сера действительно идёт на вулканизацию резины, азотная кислота — на удобрения и взрывчатку, углерод — восстановитель в пирометаллургии. Значит ложно утверждение про хлор."),
 "him-053": dict(
    options=[r"$1s^2 2s^2 2p^6 3s^2 3p^2$", r"$1s^2 2s^2 2p^6 3s^1$",
             r"$1s^2 2s^2 2p^6 3s^2 3p^4$", r"$1s^2 2s^2 2p^6 3s^2$"],
    topic="atom_pz", answer=3, needs_review=False,
    explanation=r"Магний $\mathrm{Mg}$ имеет 12 электронов. Заполняем уровни: $1s^2 2s^2 2p^6 3s^2$ — всего $2+2+6+2=12$ электронов. Это и есть электронная конфигурация атома магния."),
 "him-054": dict(
    options=[r"$\mathrm{As, K, P}$", r"$\mathrm{S, As, Se}$", r"$\mathrm{Mn, Fe, Cr}$", r"$\mathrm{N, P, Cr}$"],
    topic="atom_pz", answer=2, needs_review=False,
    explanation=r"$d$-элементы — это переходные металлы побочных подгрупп, у которых заполняется $d$-подуровень. $\mathrm{Mn}$, $\mathrm{Fe}$, $\mathrm{Cr}$ — все d-элементы. В остальных рядах есть s- и p-элементы."),
 "him-055": dict(
    options=[r"$\mathrm{As, K, P}$", r"$\mathrm{S, As, Se}$", r"$\mathrm{Mn, Fe, Cr}$", r"$\mathrm{N, P, Cr}$"],
    topic="atom_pz", answer=1, needs_review=False,
    explanation=r"$p$-элементы — элементы главных подгрупп III–VIII групп, у которых заполняется $p$-подуровень. $\mathrm{S}$, $\mathrm{As}$, $\mathrm{Se}$ — все p-элементы. В ряду А есть s-элемент $\mathrm{K}$, в рядах В и Г — d-элемент $\mathrm{Cr}$."),
 "him-056": dict(
    topic="metally", answer=2, needs_review=False,
    explanation=r"Железо реагирует с кислотами-неокислителями и активными неметаллами. С серной кислотой и хлором: $\mathrm{Fe}+\mathrm{H_2SO_4}\rightarrow\mathrm{FeSO_4}+\mathrm{H_2}$, $2\mathrm{Fe}+3\mathrm{Cl_2}\rightarrow2\mathrm{FeCl_3}$. С натрием, оксидом кальция, щёлочью и медью железо не реагирует."),
 "him-057": dict(
    options=[r"$\mathrm{H_2SO_4}$ и $\mathrm{MgCl_2}$", r"$\mathrm{CO}$ и $\mathrm{HCl}$",
             r"$\mathrm{H_2O}$ и $\mathrm{Na}$", r"$\mathrm{Na_2S}$ и $\mathrm{O_2}$"],
    topic="klassy", answer=1, needs_review=True,
    explanation=r"$\mathrm{Cr_2O_3}$ — амфотерный оксид, реагирует с кислотами: $\mathrm{Cr_2O_3}+6\mathrm{HCl}\rightarrow2\mathrm{CrCl_3}+3\mathrm{H_2O}$, а с $\mathrm{CO}$ может восстанавливаться при нагревании. Наиболее подходящий ряд — $\mathrm{CO}$ и $\mathrm{HCl}$. Реакция с $\mathrm{CO}$ требует жёстких условий, поэтому помечено для проверки учителем."),
 "him-058": dict(
    options=[r"$\mathrm{H_2SO_4}$ и $\mathrm{Al}$", r"$\mathrm{CO_2}$ и $\mathrm{HCl}$",
             r"$\mathrm{H_2O}$ и $\mathrm{Na_2O}$", r"$\mathrm{Na_2S}$ и $\mathrm{H_2}$"],
    topic="klassy", answer=0, needs_review=True,
    explanation=r"$\mathrm{CuO}$ — основный оксид, реагирует с кислотами: $\mathrm{CuO}+\mathrm{H_2SO_4}\rightarrow\mathrm{CuSO_4}+\mathrm{H_2O}$, а с алюминием — реакция алюмотермии (восстановление меди): $3\mathrm{CuO}+2\mathrm{Al}\rightarrow3\mathrm{Cu}+\mathrm{Al_2O_3}$. Ряд $\mathrm{H_2SO_4}$ и $\mathrm{Al}$ подходит; вариант с $\mathrm{H_2}$ (восстановление) тоже возможен, поэтому помечено для проверки."),
 "him-059": dict(
    topic="klassy", answer=1, needs_review=False,
    explanation=r"Гидроксид цинка $\mathrm{Zn(OH)_2}$ амфотерный, реагирует и с кислотами, и со щелочами: $\mathrm{Zn(OH)_2}+2\mathrm{HNO_3}\rightarrow\mathrm{Zn(NO_3)_2}+2\mathrm{H_2O}$ и $\mathrm{Zn(OH)_2}+2\mathrm{NaOH}\rightarrow\mathrm{Na_2[Zn(OH)_4]}$. Значит подходит ряд «щёлочь и азотная кислота»."),
 "him-060": dict(
    topic="metally", answer=2, needs_review=False,
    explanation=r"Медь образуется при вытеснении её более активным металлом из раствора соли: $\mathrm{CuCl_2}+\mathrm{Zn}\rightarrow\mathrm{Cu}\downarrow+\mathrm{ZnCl_2}$ (цинк активнее меди). Серебро менее активно меди и её не вытесняет; разложение нитрата меди даёт $\mathrm{CuO}$, а малахита — тоже $\mathrm{CuO}$."),
 "him-061": dict(
    topic="metally", answer=2, needs_review=False,
    explanation=r"Реакция возможна между активным металлом и водой: кальций активен и реагирует с водой: $\mathrm{Ca}+2\mathrm{H_2O}\rightarrow\mathrm{Ca(OH)_2}+\mathrm{H_2}\uparrow$. Медь с водой не реагирует, цинк с соляной кислотой тоже реагирует — но в ряду активности самый однозначный ответ — кальций с водой."),
 "him-062": dict(
    topic="metally", answer=0, needs_review=False,
    explanation=r"Нужно найти пару, где реакция НЕ идёт. Серебро — малоактивный металл, стоит в ряду активности после водорода и с водой не реагирует. Железо реагирует с серной кислотой, кальций — с водой, алюминий вытесняет медь из раствора $\mathrm{CuCl_2}$."),
 "him-063": dict(
    topic="rastvory", answer=1, needs_review=False,
    explanation=r"При электролизе раствора $\mathrm{CuSO_4}$ на катоде восстанавливается медь ($\mathrm{Cu^{2+}}+2\bar{e}\rightarrow\mathrm{Cu}$), на аноде окисляется вода с выделением кислорода, а в растворе накапливается серная кислота: $2\mathrm{CuSO_4}+2\mathrm{H_2O}\rightarrow2\mathrm{Cu}+\mathrm{O_2}+2\mathrm{H_2SO_4}$. Продукты: медь, кислород, серная кислота."),
 "him-064": dict(
    topic="rastvory", answer=3, needs_review=False,
    explanation=r"При электролизе раствора $\mathrm{MnCl_2}$ марганец — металл средней активности — восстанавливается на катоде, на катоде также может выделяться водород, а на аноде из хлорид-ионов выделяется хлор: продукты — марганец, водород, хлор. (Анион бескислородной кислоты $\mathrm{Cl^-}$ окисляется до $\mathrm{Cl_2}$.)"),
 "him-065": dict(
    options=[r"$\mathrm{Li}$", r"$\mathrm{Na}$", r"$\mathrm{K}$", r"$\mathrm{Cu}$"],
    topic="metally", answer=3, needs_review=False,
    explanation=r"Пирометаллургия — восстановление металла из руды при высокой температуре (углём, $\mathrm{CO}$, водородом). Так получают малоактивные металлы, например медь $\mathrm{Cu}$. Активные щелочные металлы ($\mathrm{Li}$, $\mathrm{Na}$, $\mathrm{K}$) получают только электролизом расплавов."),
 "him-066": dict(
    options=[r"$\mathrm{Mn}$", r"$\mathrm{Na}$", r"$\mathrm{Fe}$", r"$\mathrm{Cu}$"],
    topic="metally", answer=1, needs_review=False,
    explanation=r"Гидрометаллургия — получение металла из раствора его соли вытеснением другим металлом. Так нельзя получить очень активный натрий $\mathrm{Na}$: он сам бурно реагирует с водой, поэтому в водных растворах его не получают (только электролизом расплава)."),
 "him-067": dict(
    options=[r"пирометаллургия", r"электролиз расплава оксида алюминия в криолите",
             r"электролиз раствора хлорида алюминия", r"гидрометаллургия"],
    topic="metally", answer=1, needs_review=False,
    explanation=r"Алюминий — активный металл, его получают электролизом расплава оксида алюминия $\mathrm{Al_2O_3}$ в расплавленном криолите $\mathrm{Na_3AlF_6}$ (он снижает температуру плавления). Из водного раствора алюминий получить нельзя — на катоде выделялся бы водород."),
 # --- Химия в жизни / расчёты ---
 "him-068": dict(
    topic="raschety", answer=1, needs_review=True,
    explanation=r"Верные правила безопасности: ртуть нельзя выбрасывать в мусор (демеркуризация); свинцовыми красками нельзя покрывать игрушки и посуду (Б — верно); бытовую химию хранят отдельно от продуктов (В — верно); инструкции соблюдать обязательно. Верных утверждений два (Б и В), поэтому помечено для проверки учителем; как одиночный ответ выбрано Б."),
 "him-069": dict(
    topic="raschety", answer=0, needs_review=True,
    explanation=r"Нужно выбрать НЕверное утверждение. Грибы и ягоды у автодорог накапливают тяжёлые металлы и в пищу непригодны (А — неверно). Также ложно, что ионы тяжёлых металлов не влияют на здоровье (В). Правильно лить кислоту в воду (Б — верно), бензин со свинцом вреден (Г — верно). Неверных утверждений два (А и В), поэтому помечено для проверки; как одиночный ответ выбрано А."),
 "him-070": dict(
    question=r"Рассчитайте массу угля, содержащего 4\% примесей, необходимого для восстановления 46,4 г железной окалины $\mathrm{Fe_3O_4}$ (продукты реакции — железо и углекислый газ):",
    options=[r"$2{,}5$ г", r"$5$ г", r"$120$ г", r"$10$ г"],
    topic="raschety", answer=1, needs_review=False,
    explanation=r"Уравнение: $\mathrm{Fe_3O_4}+2\mathrm{C}\rightarrow3\mathrm{Fe}+2\mathrm{CO_2}$. Молярная масса окалины $M(\mathrm{Fe_3O_4})=232$ г/моль, тогда $n=\dfrac{46{,}4}{232}=0{,}2$ моль. По уравнению углерода нужно вдвое больше: $n(\mathrm{C})=0{,}4$ моль, его масса $0{,}4\cdot12=4{,}8$ г чистого углерода. Уголь содержит 4\% примесей (96\% углерода): $m=\dfrac{4{,}8}{0{,}96}=5$ г."),
}


def main():
    data = json.loads(OUT.read_text(encoding="utf-8"))
    data["source"] = "docs/30_химия_тест.pdf"
    data["topics"] = TOPICS

    miss = []
    for q in data["questions"]:
        c = C.get(q["id"])
        if not c:
            miss.append(q["id"])
            continue
        if "question" in c:
            q["question"] = c["question"]
        if "options" in c:
            q["options"] = c["options"]
        q["topic"] = c["topic"]
        q["answer"] = c["answer"]
        q["explanation"] = c["explanation"]
        q["needs_review"] = c["needs_review"]

    # Сортировка вопросов по порядку тем
    order = {t["id"]: i for i, t in enumerate(TOPICS)}
    data["questions"].sort(key=lambda q: (order.get(q["topic"], 999), q["id"]))

    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    filled = sum(1 for q in data["questions"] if q["answer"] is not None and q["explanation"])
    review = [q["id"] for q in data["questions"] if q["needs_review"]]
    print(f"himiya: заполнено {filled}/{len(data['questions'])}, needs_review {len(review)}: {review}, нет контента: {miss}")


if __name__ == "__main__":
    main()
