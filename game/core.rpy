## Sổ manh mối, thẻ ngày, danh sách cảnh ########################################

default clues = []

## Biến ẩn: không bao giờ hiện ra màn hình, chỉ đổi lời thoại và hồ sơ cuối.
default trust = 0
default guilt = 0
default hunger = 0
default gave_kyle_water = False
default orin_told_bram = False
default orin_left_note = False
default sylva_hid_medicine = False
default sylva_answered_kyle = False
default bram_shared = None
default bram_last = None
default page14 = "hero"
default seen_day1_truth = False

define CLUES = {
    "ledger": ("Sổ lương thảo của Orin", "ledger", "Lĩnh tại Hội: 100 suất khô. Nét chữ nắn nót của một đứa trẻ tin rằng chỉ cần ghi đủ thì sẽ có người đọc."),
    "kerchief": ("Khăn tay thêu hoa xanh", "kerchief", "Orin tặng Sylva. Đường thêu vụng về. Cậu tự làm lấy."),
    "pendant": ("Dấu sáp xanh", "pendant", "Mặt dây bằng đồng thau chứa dấu niêm phong màu xanh. Của mẹ Orin. Cậu không bao giờ tháo ra."),
    "knock": ("Mã gõ của tiền phong", "lantern", "Gõ ngắn, cào dài. Kyle dạy Orin vào sáng Ngày 1: ba ngắn, ba dài, ba ngắn nghĩa là \"cứu tôi\"."),
    "wire": ("Chốt dây đồng", "wire", "Dây chốt bẫy ở phòng chôn cất. Hai đầu đứt phẳng lì, trên bệ có vết xước mảnh. Đá rơi không cắt được như thế."),
    "ration": ("Ba mươi hai suất ăn thiếu", "ledger", "Trên sổ còn 34 suất. Trong túi chỉ còn 2. Ba mươi hai suất chưa bao giờ tồn tại."),
    "rope": ("Sợi thừng của Orin", "rope", "Đầu thừng đứt gọn. Không tưa một sợi. Ai đó đã cắt nó khi đầu kia vẫn còn người."),
    "sleeve": ("Ống tay áo rách", "sleeve", "Vết rách do kẹp sắt. Và một vết khác, thẳng, mảnh, do dao."),
    "meat": ("Thịt trong túi", "tray", "Veyra nói tìm thấy ở đáy túi không gian. Không có vị muối. Có một mùi hăng nhẹ mà Sylva thấy quen, nhưng không gọi tên được."),
    "knife": ("Con dao gọt bút", "knife", "Lưỡi mỏng, chuôi gỗ. Veyra dùng để gọt lông ngỗng và khắc cổ ngữ."),
    "scroll": ("Cuộn trục an thần", "scroll", "Mặt trước: AN THẦN. Mặt sau, khắc ngược: ẢO GIÁC."),
    "bowl": ("Bát nước cuối cùng", "bowl", "Nước lọc qua vải. Lá xanh nghiền nát. Vị đắng rất nhẹ."),
}

init python:
    def add_clue(key):
        if key not in store.clues:
            store.clues.append(key)
            renpy.sound.play("audio/sfx/paper.wav")
            renpy.notify("Ghi vào sổ: " + CLUES[key][0])

    SCENES = [
        ("s01", "I", "Ngày 12 · Đêm", "Kỷ luật"),
        ("s02", "I", "Ngày 3 · Chiều", "Bếp lửa"),
        ("s03", "I", "Ngày 9 · Tối", "Chuộc lỗi"),
        ("s04", "II", "Ngày 1 · Sáng", "Trước giờ sập"),
        ("s05", "II", "Ngày 10 · Đêm", "Mùi thuốc"),
        ("s06", "II", "Ngày 6 · Sáng", "Phép trừ"),
        ("s07", "III", "Ngày 13 · Rạng sáng", "Câu hỏi"),
        ("s08", "III", "Ngày 1 · Trưa", "Chốt đồng"),
        ("s09", "III", "Ngày 11 · Tối", "Đáy nồi"),
        ("s10", "III", "Ngày 12 · Chiều", "Phiên tòa"),
        ("s11", "IV", "Ngày 14", "Trang mười bốn"),
        ("s12", "IV", "Nhiều tháng sau", "Hồ sơ hiện trường"),
    ]

screen journal():
    tag menu
    default sel = (clues[-1] if clues else None)
    default tab = "clue"

    use game_menu("Sổ manh mối"):
        fixed:
            hbox:
                xpos 0 ypos -8 spacing 16
                textbutton "Manh mối" style "pz_button" text_style "pz_button_text" action SetScreenVariable("tab", "clue")
                textbutton "Tổ đội" style "pz_button" text_style "pz_button_text" action SetScreenVariable("tab", "party")
                if "knock" in clues:
                    textbutton "Bảng mã gõ" style "pz_button" text_style "pz_button_text" action SetScreenVariable("tab", "knock")

            if tab == "clue":
                if not clues:
                    text "Sổ vẫn còn trống." xpos 10 ypos 130 style "gui_text"
                vpgrid:
                    pos (0, 100) xysize (820, 690)
                    cols 4 spacing 14
                    mousewheel True
                    draggable True
                    for c in clues:
                        button:
                            xysize (188, 188)
                            background Frame("images/ui/panel.webp", 40, 40)
                            hover_background Frame("images/ui/panel_hover.webp", 40, 40)
                            selected_background Frame("images/ui/panel_hover.webp", 40, 40)
                            action SetScreenVariable("sel", c)
                            alt CLUES[c][0]
                            add "images/items/%s.webp" % CLUES[c][1] zoom .45 align (.5, .5)
                if sel:
                    fixed:
                        pos (850, 60) xysize (500, 720)
                        add Frame("images/ui/page.webp", 60, 60) xysize (500, 720)
                        vbox:
                            xpos 60 ypos 60 xsize 385 spacing 20
                            add "images/items/%s.webp" % CLUES[sel][1] zoom .7 xalign .5
                            text CLUES[sel][0] size 31 color "#6a2413" xalign .5 textalign .5
                            text CLUES[sel][1 + 1] style "pz_ink" size 25

            elif tab == "party":
                vbox:
                    ypos 110 spacing 20
                    for n, r, d in [
                        ("Kyle", "Đội trưởng, tiền phong", "Ngoài bốn mươi. Chưa bao giờ để ai trong đội phải đi trước mình."),
                        ("Veyra", "Pháp sư", "Cuối ba mươi. Giữ bản đồ cổ ngữ và túi không gian chung của cả đội."),
                        ("Orin", "Trinh sát, đạo tặc", "Mười chín tuổi. Chuyến đi thật sự đầu tiên. Ghi chép mọi thứ."),
                        ("Sylva", "Y sư", "Đầu ba mươi. Kim khâu, rễ cây, lửa. Ít khi ngủ."),
                        ("Bram", "Lá chắn", "Cuối năm mươi. Càu nhàu suốt đường. Luôn ăn sau cùng.")]:
                        hbox:
                            spacing 30
                            vbox:
                                xsize 330
                                text n size 34 color "#f0cf94"
                                text r size 22 color "#a08d74" font "fonts/BarlowCondensed-SemiBold.ttf"
                            text d size 26 color "#d8c8a8" xsize 930 yalign .5
            else:
                vbox:
                    ypos 130 spacing 30
                    text "•  một gõ ngắn        —  một cào dài" size 30 color "#d8c8a8"
                    use knock_table()

screen knock_table(act=None):
    grid 4 3:
        spacing 12
        for ch, code in KNOCK:
            button:
                xysize (250, 84)
                background Frame("images/ui/btn.webp", 40, 20)
                hover_background Frame("images/ui/btn_hover.webp", 40, 20)
                action (Function(act, ch) if act else NullAction())
                hbox:
                    align (.5, .5) spacing 18
                    text ch size 36 color "#f0cf94" yalign .5
                    text code size 32 color "#d8c8a8" yalign .5

define KNOCK = [("A", "• —"), ("B", "— • • •"), ("E", "•"), ("K", "— • —"), ("L", "• — • •"), ("N", "— •"), ("O", "— — —"), ("R", "• — •"), ("S", "• • •"), ("T", "—"), ("V", "• • • —"), ("Y", "— • — —")]

## Mở sau khi xem hết truyện
screen pages():
    tag menu
    use game_menu("Những trang rời", scroll="viewport", spacing=12):
        for lb, act, day, name in SCENES:
            button:
                xysize (1240, 76)
                background Frame("images/ui/btn.webp", 40, 20)
                hover_background Frame("images/ui/btn_hover.webp", 40, 20)
                action Start("page_" + lb)
                hbox:
                    yalign .5 xpos 30 spacing 30
                    text "Hồi [act]" size 25 color "#a08d74" xsize 110 yalign .5
                    text day size 27 color "#d8c8a8" xsize 380 yalign .5
                    text name size 30 color "#f0cf94" yalign .5

## Thẻ ngày -----------------------------------------------------------------------

screen daycard(day, sub, tally=0, after=False):
    zorder 120
    modal True
    add ("#e9e9ea" if after else "#050406")
    vbox:
        align (.5, .47) spacing 30
        if tally:
            hbox:
                xalign .5 spacing 34
                for g in range((tally + 4) // 5):
                    fixed:
                        xysize (96, 96)
                        for i in range(min(4, tally - g * 5)):
                            add Solid("#cdb98f") xysize (6, 84) pos (12 + i * 22, 6 + (i * 7) % 5) at fade_in(.12 * (g * 5 + i), .1)
                        if tally - g * 5 >= 5:
                            add Transform(Solid("#cdb98f", xysize=(112, 6)), rotate=-24) align (.5, .5) at fade_in(.12 * (g * 5 + 4), .1)
        text day xalign .5 size 62 color ("#222226" if after else "#e6d6b4") at fade_in(.3)
        text sub xalign .5 size 30 color ("#55555c" if after else "#a08d74") at fade_in(.9)
    timer (.01 if renpy.is_skipping() else 3.6) action Return()
    key "dismiss" action Return()

label chapter(day, sub, tally, stage, new_mood, after=False):
    window hide
    $ quick_menu = False
    $ renpy.block_rollback()
    stop knock fadeout 1.0
    stop amb fadeout 1.5
    stop music fadeout 1.5
    scene black with Dissolve(.8)
    $ ui_stage = stage
    $ mood = new_mood
    call screen daycard(day, sub, tally, after)
    $ quick_menu = True
    return
