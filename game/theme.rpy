## The Last Torch — hình ảnh, tông màu, hiệu ứng và nhân vật ####################

default ui_stage = 0            # 0 sạch · 1 rạn · 2 ố/cháy · 3 máu · 4 hồ sơ
default mood = "day"            # tông màu phủ lên nhân vật
default persistent.finished = False
default persistent.calm_fx = False
default persistent.show_knocks = False

init offset = 1

## Style --------------------------------------------------------------------------

style frame:
    background Frame("images/ui/panel.webp", 40, 40)

style slider:
    left_bar Frame("images/ui/bar_full.webp", 12, 0)
    right_bar Frame("images/ui/bar_empty.webp", 12, 0)
    thumb "images/ui/thumb.webp"
    thumb_offset 14
    left_gutter 0
    right_gutter 0

style bar:
    left_bar Frame("images/ui/bar_full.webp", 12, 0)
    right_bar Frame("images/ui/bar_empty.webp", 12, 0)

style vscrollbar:
    base_bar Frame("images/ui/vbar.webp", 0, 8)
    thumb Frame("images/ui/vthumb.webp", 0, 8)

style confirm_frame:
    background Frame("images/ui/panel.webp", 40, 40)

style notify_frame:
    background Frame("images/ui/choice_1.webp", 40, 20)
    padding (50, 20, 60, 20)

style notify_text:
    color "#2c1a11"
    size 25

style skip_frame:
    background Frame("images/ui/btn.webp", 40, 20)

style radio_button:
    foreground None
    selected_foreground Transform("images/ui/thumb.webp", zoom=.62, yalign=.5)

style check_button:
    foreground None
    selected_foreground Transform("images/ui/thumb.webp", zoom=.62, yalign=.5)

style history_name_text:
    size 28

style say_label:
    outlines [(2, "#0008", 0, 0)]

style pz_title:
    font "fonts/Merriweather-Light.ttf"
    size 44
    color "#f0cf94"
    outlines [(3, "#000c", 0, 0)]
    xalign 0.5
    textalign 0.5

style pz_text:
    size 28
    color "#e2d0ac"
    outlines [(2, "#000a", 0, 0)]
    textalign 0.5
    xalign 0.5
    line_spacing 5

style pz_ink:
    size 27
    color "#2a1a11"
    line_spacing 5

style pz_button:
    background Frame("images/ui/btn.webp", 40, 20)
    hover_background Frame("images/ui/btn_hover.webp", 40, 20)
    padding (44, 18, 44, 18)
    xminimum 200
    hover_sound "audio/sfx/paper.wav"

style pz_button_text:
    font "fonts/BarlowCondensed-SemiBold.ttf"
    size 30
    color "#dcc49a"
    hover_color "#fff0cc"
    insensitive_color "#6b5f52"
    xalign 0.5
    textalign 0.5

## Hộp thoại xuống cấp theo thời gian ----------------------------------------------

image ui_textbox = ConditionSwitch(
    "ui_stage == 0", "images/ui/textbox_0.webp",
    "ui_stage == 1", "images/ui/textbox_1.webp",
    "ui_stage == 2", "images/ui/textbox_2.webp",
    "ui_stage == 3", "images/ui/textbox_3.webp",
    "True", "images/ui/textbox_4.webp")

image ui_choice = ConditionSwitch(
    "ui_stage == 0", Frame("images/ui/choice_0.webp", 40, 20),
    "ui_stage == 1", Frame("images/ui/choice_1.webp", 40, 20),
    "ui_stage == 2", Frame("images/ui/choice_2.webp", 40, 20),
    "ui_stage == 3", Frame("images/ui/choice_3.webp", 40, 20),
    "True", Frame("images/ui/choice_4.webp", 40, 20))

init python:
    import math

    def _tremble(trans, st, at):
        """Hộp thoại run nhẹ ở giai đoạn cuối."""
        if store.ui_stage != 3 or persistent.calm_fx:
            trans.offset = (0, 0)
            return .25
        trans.offset = (int(2.2 * math.sin(st * 23)), int(1.6 * math.sin(st * 31 + 1)) if int(st * 2) % 5 else 0)
        return .05

    def _mood_sprite(name):
        f = "images/chara/%s.webp" % name
        TM, SM, BM = TintMatrix, SaturationMatrix, BrightnessMatrix
        M = dict(
            day=TM("#fff3d8"),
            warm=TM("#ffd9a6"),
            ash=SM(.6) * TM("#b9bec6"),
            cold=SM(.5) * TM("#8fa6be"),
            violet=SM(.6) * TM("#a596c8"),
            red=SM(.7) * TM("#d08070"),
            dark=SM(.5) * TM("#6f4c4a"),
            bw=SM(0) * TM("#b8b8b8"))
        args = []
        for k, m in M.items():
            args += ["mood == '%s'" % k, Transform(f, matrixcolor=m)]
        return ConditionSwitch(*(args + ["True", f]))

transform say_tremble:
    function _tremble

## Sprite -------------------------------------------------------------------------

image veyra = _mood_sprite("veyra_clean")
image veyra blood = _mood_sprite("veyra")
image veyra dark = "images/chara/veyra_dark.webp"
image kyle = _mood_sprite("kyle_clean")
image kyle blind = _mood_sprite("kyle_blind")
image kyle dead = _mood_sprite("kyle_dead")
image kyle shade = "images/chara/kyle_shade.webp"
image orin = _mood_sprite("orin")
image orin hurt = _mood_sprite("orin_hurt")
image orin shade = "images/chara/orin_shade.webp"
image sylva = _mood_sprite("sylva")
image sylva hollow = _mood_sprite("sylva_hollow")
image sylva shade = "images/chara/sylva_shade.webp"
image bram = _mood_sprite("bram")
image bram bound = _mood_sprite("bram_bound")
image bram shade = "images/chara/bram_shade.webp"

## Vị trí
transform at_x(x=.5, y=70, z=1.1):
    subpixel True
    xanchor .5 yanchor 0.0
    ypos y zoom z
    on show:
        xpos x alpha 0.0
        ease .45 alpha 1.0
    on replace:
        alpha 1.0
        ease .4 xpos x
    on hide:
        ease .35 alpha 0.0

transform pl:
    at_x(.2)
transform pc:
    at_x(.5)
transform pr:
    at_x(.8)
transform pcl:
    at_x(.35)
transform pcr:
    at_x(.66)
transform sit:
    at_x(.5, 250, 1.08)
transform sit_l:
    at_x(.24, 250, 1.08)
transform sit_r:
    at_x(.78, 250, 1.08)
transform close:
    at_x(.5, 60, 1.75)
transform eyes(x=.5, y=-700, z=5.2):
    subpixel True
    xanchor .5 yanchor 0.0
    xpos x ypos y zoom z

transform bg_slow:
    subpixel True
    align (.5, .5)
    zoom 1.0
    ease 24 zoom 1.06
    ease 24 zoom 1.0
    repeat

transform bg_blur:
    align (.5, .5)
    zoom 1.04 blur 9

## Hiệu ứng ----------------------------------------------------------------------

image ember_dot = Transform("images/ui/glow.webp", zoom=.014, matrixcolor=TintMatrix("#ffb060"))
image dust_dot = Transform("images/ui/glow.webp", zoom=.011, matrixcolor=TintMatrix("#c8c4b8"), alpha=.55)
image embers = SnowBlossom("ember_dot", count=26, xspeed=(-25, 25), yspeed=(-70, -28), start=6, border=40)
image dust = SnowBlossom("dust_dot", count=34, xspeed=(-14, 14), yspeed=(8, 26), start=4, border=40)

image flicker = Transform("images/ui/glow.webp", matrixcolor=TintMatrix("#ff9a40"), additive=.9)
transform flick(x=.5, y=.66, z=1.7, a=.26):
    subpixel True
    anchor (.5, .5) pos (x, y) zoom z alpha a
    block:
        ease .22 alpha a * .74 zoom z * .985
        ease .13 alpha a * 1.12
        ease .31 alpha a * .86 zoom z * 1.02
        ease .17 alpha a * 1.05 zoom z
        ease .42 alpha a * .68
        ease .2 alpha a
        repeat

transform menu_torch:
    flick(.385, .33, 1.3, .5)

transform menu_shade_pos(x, z):
    subpixel True
    xanchor .5 yanchor 1.0 xpos x ypos 1130 zoom z
    block:
        ease 5.0 yoffset 5
        ease 5.0 yoffset 0
        repeat

transform menu_drift:
    subpixel True
    align (.5, .5) zoom 1.05
    ease 18 zoom 1.13
    ease 18 zoom 1.05
    repeat

transform logo_flicker:
    zoom .88
    block:
        ease .4 alpha .93
        ease .2 alpha 1.0
        pause 1.3
        ease .1 alpha .85
        ease .15 alpha 1.0
        pause 2.1
        repeat

transform choice_in(d=0):
    alpha 0.0 yoffset 14
    pause d
    ease .3 alpha 1.0 yoffset 0

transform fade_in(d=0, t=.6):
    alpha 0.0
    pause d
    ease t alpha 1.0

image noise:
    "images/ui/noise_0.webp"
    pause .04
    "images/ui/noise_1.webp"
    pause .04
    "images/ui/noise_2.webp"
    pause .04
    repeat

image cracks = "images/ui/cracks.webp"
image vignette = "images/ui/vignette.webp"
image vignette pulse:
    "images/ui/vignette.webp"
    block:
        ease 1.6 alpha .55
        ease 1.6 alpha 1.0
        repeat

screen glitch_fx(power=1.0):
    zorder 150
    if persistent.calm_fx:
        add "#0005"
    else:
        add "noise" zoom 2.0 alpha .55 * power
        add "#8006" xoffset -6

screen static_veil(a=.12):
    zorder 90
    if not persistent.calm_fx:
        add "noise" zoom 2.0 alpha a

init python:
    def glitch(t=.2, power=1.0, snd=True):
        if renpy.is_skipping():
            return
        if snd:
            renpy.sound.play("audio/sfx/glitch.wav", channel="glitch")
        renpy.show_screen("glitch_fx", power=power)
        renpy.pause(t)
        renpy.hide_screen("glitch_fx")

    renpy.music.register_channel("glitch", "sfx", loop=False)
    renpy.music.register_channel("amb", "music", loop=True)
    renpy.music.register_channel("knock", "music", loop=True)

    def shake_on():
        return not persistent.calm_fx

    # {run}chữ run rẩy{/run}
    def _run_tag(tag, argument, contents):
        if persistent.calm_fx:
            return contents
        return [(renpy.TEXT_TAG, "shader=jitter:u__jitter=2.0,2.0")] + contents + [(renpy.TEXT_TAG, "/shader")]
    config.custom_text_tags["run"] = _run_tag

    # Âm thanh gõ có phụ đề cho người chơi cần (hoặc bật trong Tùy chọn)
    def knock_caption(s):
        if persistent.show_knocks:
            renpy.notify(s)

define fade_long = Fade(.9, .5, .9)
define flash_red = Fade(.05, .05, .45, color="#5a0a06")
define flash_white = Fade(.05, .1, .9, color="#efe6d0")
define slowdis = Dissolve(1.4)

transform quake:
    function _quake

init python:
    def _quake(trans, st, at):
        if persistent.calm_fx or st > 2.6:
            trans.offset = (0, 0)
            return None
        k = 18 * (1 - st / 2.6)
        trans.offset = (int(k * math.sin(st * 61)), int(k * math.sin(st * 47 + 2)))
        return 0

## Bối cảnh -----------------------------------------------------------------------

image bg gate = "images/bg/gate.webp"
image bg hall_warm = "images/bg/hall_warm.webp"
image bg hall_ash = "images/bg/hall_ash.webp"
image bg hall_cold = "images/bg/hall_cold.webp"
image bg hall_red = "images/bg/hall_red.webp"
image bg hall_dark = "images/bg/hall_dark.webp"
image bg chamber = "images/bg/chamber.webp"
image bg chamber_fall = "images/bg/chamber_fall.webp"
image bg corridor = "images/bg/corridor.webp"
image bg corridor_day = "images/bg/corridor_day.webp"
image bg niche = "images/bg/niche.webp"
image bg corner_violet = "images/bg/corner_violet.webp"
image bg corner_red = "images/bg/corner_red.webp"
image bg corner_ash = "images/bg/corner_ash.webp"
image bg pot = "images/bg/pot.webp"
image bg wall_hands = "images/bg/wall_hands.webp"
image bg desk = "images/bg/desk.webp"

transform item_show:
    align (.5, .32) zoom .9 alpha 0.0
    ease .5 alpha 1.0 zoom 1.25

image item knife = "images/items/knife.webp"
image item pendant = "images/items/pendant.webp"
image item kerchief = "images/items/kerchief.webp"
image item bowl = "images/items/bowl.webp"
image item pouch = "images/items/pouch.webp"
image item scroll = "images/items/scroll.webp"
image item wire = "images/items/wire.webp"
image item rope = "images/items/rope.webp"
image item tray = "images/items/tray.webp"
image item lantern = "images/items/lantern.webp"
image item ledger = "images/items/ledger.webp"
image item herb = "images/items/herb.webp"
image item sleeve = "images/items/sleeve.webp"

## Nhân vật -----------------------------------------------------------------------

image ctc_ember:
    "images/ui/thumb.webp"
    zoom .7 alpha .3
    ease .5 alpha 1.0
    ease .5 alpha .3
    repeat

define narrator = Character(None, ctc="ctc_ember", what_color="#3a2618")
define v = Character("Veyra", color="#9fc08a", ctc="ctc_ember")
define k = Character("Kyle", color="#e0b05c", ctc="ctc_ember")
define o = Character("Orin", color="#e8935a", ctc="ctc_ember")
define s = Character("Sylva", color="#e58a7a", ctc="ctc_ember")
define b = Character("Bram", color="#c8c0b4", ctc="ctc_ember")
define x = Character("???", color="#a89888", ctc="ctc_ember")
define e1 = Character("Trưởng đoàn khảo sát", color="#d0d0d4", ctc="ctc_ember")
define e2 = Character("Người chép sử", color="#a8b4c4", ctc="ctc_ember")
## Lời giữa màn hình. Style riêng, vì style window/say_dialogue đang khóa
## hộp thoại xuống đáy (xsize 1560, ypos 66). Gán what_xpos cùng what_xalign
## khiến điểm neo nằm ở mép trái nên nửa câu bị đẩy ra ngoài màn hình.
style center_window is empty:
    xfill True
    yfill True
    background None

style center_text is default:
    xalign 0.5
    yalign 0.5
    text_align 0.5
    layout "subtitle"
    size 40
    color "#e6d6b4"
    xmaximum 1500

define centered_big = Character(None, window_style="center_window", what_style="center_text", ctc=None)
