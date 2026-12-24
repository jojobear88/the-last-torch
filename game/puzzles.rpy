## Câu đố ########################################################################
## Mọi câu đố đều có gợi ý; sau hai lần gợi ý người chơi có thể bỏ qua.

default pz_hint = 0

init python:
    def pz_hint_up():
        store.pz_hint = min(3, store.pz_hint + 1)
        renpy.restart_interaction()

screen pz_shell(title, desc, hints, dim=0.0):
    modal True
    add "bg desk"
    if dim:
        add "vignette" alpha min(1.0, dim)
    vbox:
        xalign .5 ypos 26 spacing 8
        text title style "pz_title"
        text desc style "pz_text" xmaximum 1500
    hbox:
        align (.985, .975) spacing 14
        if pz_hint < 2:
            textbutton "Gợi ý" style "pz_button" text_style "pz_button_text" action Function(pz_hint_up)
        else:
            textbutton "Bỏ qua câu đố" style "pz_button" text_style "pz_button_text" action Return("skip")
    if pz_hint:
        frame:
            align (.02, .97) xmaximum 1080
            background Frame("images/ui/choice_1.webp", 40, 20)
            padding (50, 24, 60, 24)
            text hints[min(pz_hint, len(hints)) - 1] style "pz_ink" size 25

## 1 — Ghép bản đồ -----------------------------------------------------------------
default map_rot = []

init python:
    def map_turn(i):
        store.map_rot[i] = (store.map_rot[i] + 1) % 4
        renpy.sound.play("audio/sfx/paper.wav")
        renpy.restart_interaction()

screen pz_map():
    use pz_shell("Tấm bản đồ rách", "Chạm vào từng mảnh để xoay. Ghép lại thành đường đi liền mạch.", ["Mỗi hành lang phải nối thẳng với một căn phòng.", "La bàn ở góc trên bên trái, núi ở góc trên bên phải, dấu đỏ ở hàng dưới cùng."])
    $ done = not any(map_rot)
    fixed:
        xysize (740, 740) align (.5, .56)
        for i in range(9):
            imagebutton:
                pos ((i % 3) * (240 if done else 247), (i // 3) * (240 if done else 247))
                idle Transform("images/ui/map_%d.webp" % i, rotate=map_rot[i] * 90, rotate_pad=False)
                hover Transform("images/ui/map_%d.webp" % i, rotate=map_rot[i] * 90, rotate_pad=False, matrixcolor=BrightnessMatrix(.08))
                action (NullAction() if done else Function(map_turn, i))
                alt "Mảnh bản đồ %d" % (i + 1)
    if done:
        timer 1.1 action Return("ok")

label puzzle_map:
    $ quick_menu = False
    $ pz_hint = 0
    $ map_rot = [renpy.random.randint(1, 3) for _i in range(9)]
    call screen pz_map with dissolve
    $ quick_menu = True
    return

## 2 — Chốt bẫy --------------------------------------------------------------------
default pin_val = [0, 0, 0, 0, 0]
default pin_note = ["", "", "", "", ""]
default pin_tries = 0
define PIN_KEY = [3, 1, 5, 2, 4]

init python:
    def pin_move(i, d):
        store.pin_val[i] = max(0, min(5, store.pin_val[i] + d))
        store.pin_note[i] = ""
        renpy.sound.play("audio/sfx/click.wav")
        renpy.restart_interaction()

    def pin_try():
        store.pin_tries += 1
        for i in range(5):
            a, t = store.pin_val[i], PIN_KEY[i]
            store.pin_note[i] = "khớp" if a == t else ("chùng" if a < t else "căng")
        renpy.sound.play("audio/sfx/clank.wav" if store.pin_val == PIN_KEY else "audio/sfx/tap.wav")
        renpy.restart_interaction()

screen pz_lock():
    use pz_shell("Năm chốt sắt", "Nâng từng chốt tới đúng độ sâu rồi thử móc. Chốt chùng thì nâng thêm, chốt căng thì hạ xuống.", ["Mỗi lần thử, đèn lại cạn đi một chút. Đọc kỹ từng chốt rồi hãy thử tiếp.", "Chốt đầu ở nấc 3, chốt giữa ở nấc cao nhất."], dim=.25 + pin_tries * .09)
    $ done = (pin_val == PIN_KEY and pin_note[0] == "khớp")
    frame:
        align (.5, .5) xysize (1180, 560)
        hbox:
            align (.5, .5) spacing 40
            for i in range(5):
                vbox:
                    spacing 12 xsize 180
                    fixed:
                        xysize (180, 300)
                        add Solid("#0c090b") xysize (104, 300) xalign .5
                        for n in range(6):
                            add Solid("#4a3a2c") xysize (104, 2) xalign .5 ypos 40 + n * 36
                        add "images/ui/pin.webp" xalign .5 ypos (180 - pin_val[i] * 36 - 95) matrixcolor (TintMatrix("#ffcf70") if pin_note[i] == "khớp" else TintMatrix("#b8b0a8"))
                    text (pin_note[i] or "nấc %d" % pin_val[i]) xalign .5 size 26 color ("#ffcf70" if pin_note[i] == "khớp" else "#d8c8a8")
                    hbox:
                        xalign .5 spacing 6
                        textbutton "Nâng" style "pz_button" text_style "pz_button_text" xminimum 88 xpadding 14 text_size 25 action (NullAction() if done else Function(pin_move, i, 1))
                        textbutton "Hạ" style "pz_button" text_style "pz_button_text" xminimum 78 xpadding 14 text_size 25 action (NullAction() if done else Function(pin_move, i, -1))
    textbutton "Thử móc" style "pz_button" text_style "pz_button_text" align (.5, .85) action (NullAction() if done else Function(pin_try))
    if done:
        timer 1.2 action Return("ok")

label puzzle_lock:
    $ quick_menu = False
    $ pz_hint = 0
    $ pin_val = [0, 0, 0, 0, 0]
    $ pin_note = ["", "", "", "", ""]
    $ pin_tries = 0
    call screen pz_lock with dissolve
    $ quick_menu = True
    return

## 3 — Ấn mộ -----------------------------------------------------------------------
default sig_seq = []
define SIG_KEY = ["crown", "sword", "sun", "eye", "gate"]
define SIG_NAME = {"crown": "Vương miện", "sword": "Thanh kiếm", "sun": "Mặt trời", "eye": "Con mắt", "gate": "Cánh cổng"}

init python:
    def sig_press(n):
        q = store.sig_seq
        if n in q:
            return
        q.append(n)
        if q != SIG_KEY[:len(q)]:
            store.sig_seq = []
            renpy.sound.play("audio/sfx/clank.wav")
            renpy.notify("Các ấn đá bật trở ra.")
        else:
            renpy.sound.play("audio/sfx/grind.wav" if len(q) == 5 else "audio/sfx/tap.wav")
        renpy.restart_interaction()

screen pz_sigil():
    use pz_shell("Năm ấn của lãnh chúa", "Ấn các phiến đá theo đúng thứ tự bài minh.", ["Bài minh kể theo trình tự thời gian. Để ý chữ \"khi còn\" và \"đã\".", "Bắt đầu bằng vương miện, kết thúc bằng cánh cổng. Ngài buông kiếm lúc trời còn sáng."])
    $ done = len(sig_seq) == 5
    fixed:
        xysize (900, 330) align (.5, .3)
        add Frame("images/ui/page_wide.webp", 60, 60) xysize (900, 330)
        text "{i}Ngài đội vương miện, và thiên hạ cúi đầu.\nCánh cổng chỉ khép khi mắt ngài đã nhắm.\nMặt trời lặn sau khi ngài buông kiếm.\nMắt ngài còn mở nhìn vầng dương tắt hẳn.{/i}" style "pz_ink" size 31 align (.5, .5) textalign .5 line_spacing 12
    hbox:
        align (.5, .72) spacing 28
        for n in ["eye", "sun", "gate", "crown", "sword"]:
            button:
                xysize (230, 270)
                background Frame("images/ui/panel.webp", 40, 40)
                hover_background Frame("images/ui/panel_hover.webp", 40, 40)
                action (NullAction() if done else Function(sig_press, n))
                alt SIG_NAME[n]
                vbox:
                    align (.5, .5) spacing 6
                    add "images/ui/sigil_%s.webp" % n zoom .78 xalign .5 matrixcolor TintMatrix("#ffcf70" if n in sig_seq else "#8d8070")
                    text SIG_NAME[n] size 24 color "#d8c8a8" xalign .5
    if done:
        timer 1.3 action Return("ok")

label puzzle_sigil:
    $ quick_menu = False
    $ pz_hint = 0
    $ sig_seq = []
    call screen pz_sigil with dissolve
    $ quick_menu = True
    return

## 4/9 — Khám nghiệm (dùng cho Sylva, Bram và đoàn khảo sát) ------------------------
default ex_seen = []

screen pz_examine(title, desc, items, page="page"):
    use pz_shell(title, desc, ["Chạm vào từng vật để xem kỹ.", "Xem hết mọi vật thì mới rút ra kết luận được."])
    default cur = None
    hbox:
        pos (90, 210) spacing 40
        vpgrid:
            cols 3 spacing 20 xsize 860
            for i, (img, name, body) in enumerate(items):
                button:
                    xysize (270, 300)
                    background Frame("images/ui/panel.webp", 40, 40)
                    hover_background Frame("images/ui/panel_hover.webp", 40, 40)
                    action [SetScreenVariable("cur", i), AddToSet(ex_seen, i), Play("sound", "audio/sfx/paper.wav")]
                    alt name
                    vbox:
                        align (.5, .5) spacing 8
                        add img fit "contain" xysize (180, 180) xalign .5
                        text name size 23 xalign .5 textalign .5 xmaximum 240 color ("#ffcf70" if i in ex_seen else "#d8c8a8")
        fixed:
            xysize (800, 640)
            add Frame("images/ui/%s.webp" % page, 60, 60) xysize (800, 640)
            vbox:
                xpos 80 ypos 70 xsize 640 spacing 24
                if cur is None:
                    text "Bắt đầu từ đâu cũng được." style "pz_ink"
                else:
                    text items[cur][1] size 36 color "#6a2413"
                    text items[cur][2] style "pz_ink" size 29 line_spacing 9
    if len(ex_seen) >= len(items):
        textbutton "Đã xem đủ" style "pz_button" text_style "pz_button_text" align (.5, .97) action Return("ok") at fade_in(.2)

label puzzle_examine(title, desc, items, page="page"):
    $ quick_menu = False
    $ pz_hint = 0
    $ ex_seen = []
    call screen pz_examine(title, desc, items, page) with dissolve
    $ quick_menu = True
    return

## 5 — Phép trừ --------------------------------------------------------------------
default rat_val = 20

init python:
    def rat_add(d):
        store.rat_val = max(0, min(99, store.rat_val + d))
        renpy.sound.play("audio/sfx/click.wav")
        renpy.restart_interaction()

    def rat_check():
        if store.rat_val == 34:
            return "ok"
        renpy.sound.play("audio/sfx/tap.wav")
        renpy.notify("Không khớp. Đếm lại.")

screen pz_ration():
    use pz_shell("Sổ lương thảo", "Theo sổ, trong túi phải còn bao nhiêu suất?", ["Trừ lần lượt: đường đi, Ngày 1, rồi bốn ngày tiếp theo.", "100 − 40 − 10 − 16."])
    hbox:
        align (.5, .5) spacing 70
        fixed:
            xysize (820, 640)
            add Frame("images/ui/page_old.webp", 60, 60) xysize (820, 640)
            text "{size=36}{color=#6a2413}Orin ghi{/color}{/size}\n\nLĩnh tại Hội:  100 suất khô.\n\nĐường tới lăng: 4 ngày. Năm người, mỗi người 2 suất một ngày.\n\nNgày 1: năm người, vẫn 2 suất.\n\nNgày 2 đến hết Ngày 5: mỗi người 1 suất. Đội trưởng không nuốt được đồ khô, chỉ uống nước cháo, không tính." style "pz_ink" xpos 80 ypos 70 xsize 660
        vbox:
            yalign .5 spacing 28
            text "Phải còn" style "pz_text" size 34
            text "[rat_val]" size 130 color "#ffcf70" xalign .5
            hbox:
                xalign .5 spacing 12
                for d in (-10, -1, 1, 10):
                    textbutton ("%+d" % d).replace("-", "−") style "pz_button" text_style "pz_button_text" xminimum 100 xpadding 16 action Function(rat_add, d)
            textbutton "Chốt số" style "pz_button" text_style "pz_button_text" xalign .5 action Function(rat_check)

label puzzle_ration:
    $ quick_menu = False
    $ pz_hint = 0
    $ rat_val = 20
    call screen pz_ration with dissolve
    $ quick_menu = True
    return

## 6 — Mảnh ký ức ------------------------------------------------------------------
default mem_order = []
default mem_sel = None
define MEM = [
    "Orin gõ dọc hành lang rồi giơ ngón cái. Sạch bẫy.",
    "Veyra xin vào sau cùng, để \"chép lại cổ ngữ trên cửa\".",
    "Tôi đặt tay lên viên ma thạch. Nó ấm.",
    "Một tiếng \"tách\" rất khẽ. Sau lưng tôi.",
    "Tôi quay lại, và thấy ai đang cúi xuống bên sợi dây đồng.",
    "Tôi đẩy Orin ra khỏi vòm cửa. Trần sập.",
]

init python:
    def mem_pick(i):
        if store.mem_sel is None:
            store.mem_sel = i
        else:
            j = store.mem_sel
            m = store.mem_order
            m[i], m[j] = m[j], m[i]
            store.mem_sel = None
        renpy.sound.play("audio/sfx/paper.wav")
        renpy.restart_interaction()

screen pz_memory():
    use pz_shell("Ký ức bị xáo", "Chọn hai mảnh để đổi chỗ. Xếp lại đúng thứ tự.", ["Orin báo an toàn trước tiên. Trần sập sau cùng.", "Tiếng \"tách\" vang lên khi tay tôi đã chạm vào ma thạch."])
    $ done = mem_order == [0, 1, 2, 3, 4, 5]
    vbox:
        align (.5, .53) spacing 12
        for i, m in enumerate(mem_order):
            button:
                xysize (1180, 104)
                background Frame("images/ui/choice_%d.webp" % (2 if m != i else 0), 40, 20)
                hover_background Frame("images/ui/choice_hover.webp", 40, 20)
                selected_background Frame("images/ui/choice_hover.webp", 40, 20)
                selected (mem_sel == i)
                action (NullAction() if done else Function(mem_pick, i))
                text "[i + 1].  " + MEM[m] style "pz_ink" size 29 xpos 50 yalign .5
    text "Mảnh giấy sạch là mảnh đã nằm đúng chỗ." style "pz_text" size 23 yalign .9
    if done:
        timer 1.0 action Return("ok")

label puzzle_memory:
    $ quick_menu = False
    $ pz_hint = 0
    $ mem_order = [3, 5, 1, 4, 0, 2]
    $ mem_sel = None
    call screen pz_memory with dissolve
    $ quick_menu = True
    return

## 7 — Mặt sau cuộn trục --------------------------------------------------------------
default cip_val = ["", "", "", "", "", ""]
define CIP_KEY = ["A", "O", "G", "I", "A", "C"]
define CIP_LET = ["", "A", "C", "G", "H", "I", "N", "O", "T"]

init python:
    def cip_turn(i, d=1):
        store.cip_val[i] = CIP_LET[(CIP_LET.index(store.cip_val[i]) + d) % len(CIP_LET)]
        renpy.sound.play("audio/sfx/click.wav")
        renpy.restart_interaction()

screen rune_word(w, z=.5, col="#2a1a11"):
    hbox:
        spacing 2
        for ch in w:
            if ch == " ":
                null width 26
            else:
                add "images/ui/rune_%s.webp" % ch zoom z matrixcolor TintMatrix(col)

screen pz_cipher():
    use pz_shell("Mặt sau cuộn trục", "Chạm vào ô chữ dưới mỗi cổ ngữ để đổi chữ cái. Đối chiếu với những chữ đã biết nghĩa.", ["Chữ đầu và chữ thứ năm giống nhau. Tìm nó trong \"CÁT\".", "Hai từ. Từ đầu có hai chữ: chữ thứ hai cũng nằm cuối từ \"GIÓ\"."])
    $ done = cip_val == CIP_KEY
    fixed:
        xysize (1500, 270) align (.5, .3)
        add Frame("images/ui/page_wide.webp", 60, 60) xysize (1500, 270)
        hbox:
            align (.5, .5) spacing 60
            for w, m in [("AN THAN", "mặt trước: \"AN THẦN\""), ("GIO", "chuông ở cổng lăng: \"GIÓ\""), ("CAT", "đồng hồ của Kyle: \"CÁT\"")]:
                vbox:
                    spacing 8
                    use rune_word(w)
                    text m style "pz_ink" size 24 xalign .5
    hbox:
        align (.5, .67) spacing 16
        for i, ch in enumerate(CIP_KEY):
            if i == 2:
                null width 50
            vbox:
                spacing 14
                add "images/ui/rune_%s.webp" % ch xalign .5 zoom 1.25 matrixcolor TintMatrix("#ff9a50" if done else "#e2c48c")
                button:
                    xysize (140, 120) xalign .5
                    background Frame("images/ui/btn.webp", 40, 20)
                    hover_background Frame("images/ui/btn_hover.webp", 40, 20)
                    action (NullAction() if done else Function(cip_turn, i))
                    alternate (NullAction() if done else Function(cip_turn, i, -1))
                    alt "Ô chữ %d" % (i + 1)
                    text (cip_val[i] or "·") size 60 color "#ffcf70" align (.5, .5)
    if done:
        timer 1.4 action Return("ok")

label puzzle_cipher:
    $ quick_menu = False
    $ pz_hint = 0
    $ cip_val = ["", "", "", "", "", ""]
    call screen pz_cipher with dissolve
    $ quick_menu = True
    return

## 8 — Tiếng gõ ---------------------------------------------------------------------
default kn_ans = []
define KN_KEY = "VEYRA"

init python:
    def kn_play(i):
        renpy.music.play("audio/sfx/morse_%s.wav" % KN_KEY[i], channel="sound")

    def kn_put(ch):
        i = len(store.kn_ans)
        if i >= 5:
            return
        if KN_KEY[i] == ch:
            store.kn_ans.append(ch)
            renpy.sound.play("audio/sfx/click.wav", channel="glitch")
            if i < 4:
                kn_play(i + 1)
        else:
            renpy.notify("Không phải nhịp đó.")
            kn_play(i)
        renpy.restart_interaction()

screen pz_knock():
    use pz_shell("Tiếng gõ trong góc tối", "Nghe từng nhịp rồi tìm chữ tương ứng trong bảng của Kyle. Ngắn là gõ, dài là cào.", ["Bấm \"Nghe lại\" bao nhiêu lần cũng được, hoặc bấm \"Hiện nhịp\" để nhìn thay vì nghe.", "Năm chữ. Là một cái tên."])
    default seen = persistent.show_knocks
    $ i = len(kn_ans)
    vbox:
        align (.5, .56) spacing 34
        hbox:
            xalign .5 spacing 18
            for j in range(5):
                frame:
                    xysize (130, 130)
                    background Frame("images/ui/%s.webp" % ("panel_hover" if j == i else "panel"), 40, 40)
                    text (kn_ans[j] if j < i else "") size 64 color "#ffcf70" align (.5, .5)
        hbox:
            xalign .5 spacing 20
            textbutton "Nghe lại" style "pz_button" text_style "pz_button_text" action (Function(kn_play, i) if i < 5 else NullAction())
            textbutton "Hiện nhịp" style "pz_button" text_style "pz_button_text" action ToggleScreenVariable("seen")
            text (dict(KNOCK)[KN_KEY[i]] if seen and i < 5 else "") size 44 color "#ffcf70" yalign .5 min_width 200
        fixed:
            xysize (1040, 290) xalign .5
            use knock_table(kn_put)
    timer .8 action Function(kn_play, 0)
    if i == 5:
        timer 1.2 action Return("ok")

label puzzle_knock:
    $ quick_menu = False
    $ pz_hint = 0
    $ kn_ans = []
    call screen pz_knock with dissolve
    $ quick_menu = True
    return
