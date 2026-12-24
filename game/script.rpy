## The Last Torch — điểm bắt đầu ##################################################

label start:
    $ quick_menu = False
    scene black
    call screen content_note
    jump s01

screen content_note():
    modal True
    add "#050406"
    vbox:
        align (.5, .46) spacing 34 xmaximum 1150
        text "Trước khi xuống" size 48 color "#e6d6b4" xalign .5
        text "Đây là một câu chuyện tâm lý kinh dị. Truyện có cái chết, thao túng tâm lý, tự làm đau bản thân, đầu độc và ăn thịt người. Có hình ảnh nhấp nháy, rung lắc.\n\nThứ tự các ngày bị xáo trộn. Không phải ai kể chuyện cũng đáng tin." size 29 color "#b9a58a" textalign .5 line_spacing 10 xalign .5
        vbox:
            xalign .5 spacing 10
            textbutton ("Giảm chớp nháy, rung: " + ("BẬT" if persistent.calm_fx else "TẮT")) style "pz_button" text_style "pz_button_text" xalign .5 action ToggleField(persistent, "calm_fx")
            textbutton ("Hiện phụ đề cho tiếng gõ: " + ("BẬT" if persistent.show_knocks else "TẮT")) style "pz_button" text_style "pz_button_text" xalign .5 action ToggleField(persistent, "show_knocks")
        textbutton "Châm đuốc" style "pz_button" text_style "pz_button_text" text_size 36 xalign .5 action Return()

## Mở lại từng cảnh từ "Những trang rời"
label page_s01:
    jump s01
label page_s02:
    jump s02
label page_s03:
    jump s03
label page_s04:
    jump s04
label page_s05:
    $ clues = ["kerchief", "pendant", "ledger", "knock"]
    jump s05
label page_s06:
    $ clues = ["kerchief", "pendant", "ledger", "knock"]
    jump s06
label page_s07:
    $ clues = ["kerchief", "pendant", "ledger", "knock", "rope", "sleeve", "meat", "wire", "ration"]
    jump s07
label page_s08:
    $ clues = ["kerchief", "pendant", "ledger", "knock", "rope", "sleeve", "meat", "wire", "ration"]
    jump s08
label page_s09:
    $ clues = ["kerchief", "pendant", "ledger", "knock", "rope", "sleeve", "meat", "wire", "ration", "knife"]
    jump s09
label page_s10:
    $ clues = ["kerchief", "pendant", "ledger", "knock", "rope", "sleeve", "meat", "wire", "ration", "knife", "scroll"]
    jump s10
label page_s11:
    $ clues = ["kerchief", "pendant", "ledger", "knock", "rope", "sleeve", "meat", "wire", "ration", "knife", "scroll"]
    jump s11
label page_s12:
    $ clues = list(CLUES)
    jump s12
