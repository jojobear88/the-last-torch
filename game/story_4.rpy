## HỒI IV — CĂN PHÒNG KHÔNG LỐI THOÁT ##################################################

## Màn hình tách đôi: trái là lời kể, phải là sự thật -------------------------------------
init python:
    def _half(bg, sprites, tint):
        """Dựng một nửa khung cảnh 950x1080."""
        ch = [Transform("images/bg/%s.webp" % bg, xpos=-485)]
        for name, x, y, z in sprites:
            ch.append(Transform("images/chara/%s.webp" % name, xanchor=.5, xpos=x, ypos=y, zoom=z))
        return Transform(Fixed(*ch, xysize=(950, 1080)), crop=(0, 0, 950, 1080), matrixcolor=tint)

image split_L1 = _half("corner_ash", [("kyle_blind", 330, 300, .95), ("veyra_clean", 700, 90, 1.0)], TintMatrix("#ffd9a0"))
image split_R1 = _half("corner_ash", [("kyle_blind", 250, 330, .95), ("veyra_dark", 800, 60, 1.1)], SaturationMatrix(.15) * TintMatrix("#9a8c98"))
image split_L2 = _half("niche", [("orin", 330, 170, .95), ("veyra_clean", 690, 60, 1.05)], TintMatrix("#ffe0b0"))
image split_R2 = _half("niche", [("orin_hurt", 280, 330, .9), ("veyra_dark", 740, 30, 1.2)], SaturationMatrix(.25) * TintMatrix("#a08a94"))
image split_L3 = _half("hall_red", [("bram", 300, 40, 1.15), ("veyra_clean", 720, 150, .95)], TintMatrix("#ffc890"))
image split_R3 = _half("hall_dark", [("bram_bound", 270, 260, 1.0), ("veyra_dark", 720, 40, 1.15)], SaturationMatrix(.3) * TintMatrix("#b09aa0"))
image split_L4 = _half("hall_warm", [("sylva", 300, 110, 1.0), ("veyra_clean", 670, 80, 1.02)], TintMatrix("#ffe2b4"))
image split_R4 = _half("corner_red", [("sylva_hollow", 480, 170, 1.05)], SaturationMatrix(.2) * TintMatrix("#9c8c9c"))

transform split_l:
    xpos 0 xoffset -950
    ease .7 xoffset 0
transform split_r:
    xpos 970 xoffset 950
    ease .7 xoffset 0

screen split(n, left, right):
    zorder 5
    add "#050406"
    add "split_L%d" % n at split_l
    add "split_R%d" % n at split_r
    add Solid("#0a0608") xysize (14, 1080) xpos 953
    text left pos (475, 34) xanchor .5 xmaximum 860 textalign .5 size 29 color "#fff0cc" outlines [(3, "#000c", 0, 0)] at fade_in(.7)
    text right pos (1445, 34) xanchor .5 xmaximum 860 textalign .5 size 29 color "#e0c4c4" outlines [(3, "#000c", 0, 0)] at fade_in(2.0)

## Cảnh 11 · Ngày 14 · Veyra — Twist 3 ----------------------------------------------------
label s11:
    call chapter("Ngày thứ mười bốn", "", 14, 3, "dark")
    play amb "audio/amb/tomb.wav" fadein 3.0
    play knock "audio/amb/knock_slow.wav" fadein 5.0
    $ renpy.music.set_volume(.5, 0, channel="knock")
    scene bg hall_dark at bg_slow
    show flicker at flick(.5, .74, .8, .13)
    show vignette pulse
    with slowdis

    "Đèn vẫn sáng."
    "Chừng nào đèn còn sáng, chúng tôi vẫn là một đội."
    "Mảnh ma thạch giờ chỉ bằng hạt gạo."
    "Bram ngồi tựa cột. Tôi đã thôi chào lão mỗi khi đi qua."
    scene bg corner_red at bg_slow
    show vignette pulse
    show kyle blind at sit
    with dissolve
    "Sylva nằm cạnh Kyle. Cô nằm nghiêng, một tay đặt trên má anh, như đang dỗ anh ngủ. Bên cạnh là cái bát gỗ. Đã cạn."
    show item bowl at item_show
    $ add_clue("bowl")
    pause .8
    hide item with dissolve
    v "Sylva. Dậy đi em."
    "Tay cô lạnh. Lạnh từ lâu rồi. Trên môi cô còn dính một mẩu lá xanh."
    "Hôm qua cô đưa bát cho tôi trước. \"Anh uống trước đi.\" Tôi đã nhấp một ngụm. Đắng. Tôi nói để dành cho em."
    "Cô nhìn tôi, và cười. Lần đầu tiên sau nhiều ngày, cô cười bằng cả mắt."
    s "{i}Vâng. Em biết là anh sẽ nói thế.{/i}"
    "Rồi cô uống. Rồi cô đỡ đầu Kyle dậy, đưa bát lên môi anh."
    if gave_kyle_water:
        "Kyle ngậm chặt miệng, quay đi. Nước chảy xuống cằm. Anh đã nhận ra vị đắng. Anh không muốn được giải thoát kiểu đó."
    else:
        "Kyle không nuốt nổi nữa. Nước chảy xuống cằm. Cổ anh khô tới mức ngay cả chất độc cũng không đi qua được."
    if sylva_answered_kyle:
        "Cô ghé sát tai anh, thì thầm rất lâu. Tôi hỏi cô nói gì. Cô bảo: em kể cho anh ấy nghe về một đứa nhỏ."
    "Cô áp tay lên má anh. Người đàn ông từng từ chối cô. Tay cô run một lúc. Rồi thôi run."
    "Tôi ngồi nhìn. Tôi có thể đã nói gì đó. Tôi không phải là y sư."
    "Giờ chỉ còn hai chúng tôi. Và cái túi."
    show item pouch at item_show
    pause .8
    hide item with dissolve
    "Tôi mở ấn. Tôi thò tay vào, tới tận vai."
    play sound "audio/sfx/paper.wav"
    "Tro. Tro, và mùi mục rữa."
    "Nó rỗng từ Ngày 6. Tôi biết chứ. Tôi chỉ nghĩ có khi mình nhớ nhầm."
    "Không còn ai để chia phần nữa. Không còn ai để trông chừng. Không còn ai để..."
    "Không còn ai để đổ lỗi."
    pause .8
    show item ledger at item_show
    "Tôi tìm được cuốn sổ của Orin. Mười ba trang đã kín chữ. Tám trang của thằng bé. Năm trang của tôi."
    hide item with dissolve
    "Còn trang mười bốn."
    v "Phải có người kể lại chuyện này cho đàng hoàng. Đúng không, Kyle?"
    window hide

    ## --- Trang mười bốn: lời kể và sự thật
    $ quick_menu = False
    stop knock fadeout 1.0
    play music "audio/music/title.wav" fadein 3.0
    show screen split(1, "\"Tôi đã giữ chặt tay Kyle, cho tới khi đá vùi cả hai.\"", "Hắn gỡ từng ngón tay của Kyle ra khỏi tay mình.")
    with dissolve
    pause 3.2
    v "Ngày thứ nhất. Tôi đã cố giữ tay anh ấy lại."
    v "Từ đó trở đi, tôi chăm sóc Kyle như anh em ruột."
    "Bát nước luôn đặt cách tay Kyle đúng một gang. Đủ gần để ai cũng thấy là hắn có mang nước tới."
    hide screen split
    show screen split(2, "\"Tôi đã lao vào ngách, cố kéo Orin ra.\"", "Orin gọi tên hắn. Hắn soi đèn vào, nhìn, rồi cắt dây.")
    with dissolve
    $ glitch(.12, .8)
    pause 3.0
    v "Ngày thứ chín. Orin hy sinh khi mở lối thoát cho cả đội. Tôi là người cuối cùng cậu ấy nhìn thấy."
    "Câu cuối là thật."
    hide screen split
    show screen split(3, "\"Bram phát điên và lao vào tôi.\"", "Bram đã bị trói từ trước đó một canh giờ.")
    with dissolve
    $ glitch(.12, .8)
    pause 3.0
    v "Ngày thứ mười hai. Tôi buộc phải tự vệ."
    "Con dao gọt bút. Tôi vừa dùng nó để gọt cây bút này."
    hide screen split
    show screen split(4, "\"Bên bếp lửa Ngày 3, chúng tôi vẫn còn cười.\"", "Ngày 3, Kyle gào suốt đêm. Không có bếp lửa. Không ai cười.")
    with dissolve
    $ glitch(.18, 1.0)
    pause 3.4
    v "Ngày thứ ba. Mọi người ngồi quanh bếp lửa. Kyle đứng dậy, vỗ vai tôi..."
    "Kyle đứng dậy."
    "Bằng đôi chân nào?"
    pause .8
    hide screen split
    scene bg hall_dark at bg_slow
    show flicker at flick(.5, .74, .6, .1)
    show vignette pulse
    show veyra blood at pc
    with flash_red
    $ quick_menu = True
    "Bút còn mực cho một câu nữa. Câu mà người ta sẽ đọc."
    menu:
        "\"Tôi đã bảo vệ Kyle đến hơi thở cuối cùng.\"":
            $ page14 = "hero"
            "Tôi viết. Nét chữ đẹp, đều. Tôi đọc lại, và tôi khóc. Người đàn ông trong câu này thật tốt."
        "\"Chúng tôi đều có lỗi.\"":
            $ page14 = "shared"
            "Tôi viết \"chúng tôi\". Chữ ấy rộng rãi làm sao. Đứng nép vào trong đó, chẳng ai thấy mình đâu nữa."
        "\"Tôi đã cắt sợi dây.\"":
            $ page14 = "truth"
            "Tôi viết: \"Tôi đã cắt\"."
            "Tay tôi dừng lại. Bút không hỏng. Mực vẫn còn."
            $ glitch(.2)
            "Tôi viết tiếp: \"...giảm phần ăn của chính mình để nhường mọi người.\""
            "Đấy. Vậy cũng là sự thật. Gần như thế."
    play sound "audio/sfx/snuff.wav"
    hide flicker
    with Dissolve(.2)
    "Ngọn đèn hắt lên một cái."
    show flicker at flick(.5, .74, .35, .08)
    "Tôi bò tới chỗ Kyle. Tôi cần nghe một câu thôi. Chỉ một câu."
    stop music fadeout 4.0
    scene bg corner_red
    show vignette
    show kyle blind at sit
    show veyra dark at pr
    with slowdis
    v "Kyle. Anh còn thức không?"
    k "..."
    v "Anh biết là tôi đã cố hết sức mà. Anh nói đi. Anh chỉ cần nói thế thôi."
    v "Nói là không phải lỗi của tôi."
    v "Kyle. Tôi xin anh. Tôi đã ở lại. Tôi đâu có bỏ anh lại. Tôi ở đây với anh tới tận bây giờ."
    v "{run}Nói đi!{/run}"
    pause 1.2
    "Kyle quay mặt về phía giọng nói của tôi. Dưới lớp băng, tôi không biết anh có đang nhìn hay không."
    "Bàn tay anh rời khỏi tay Sylva. Rồi, rất chậm, một ngón tay chạm xuống đá."
    play sound "audio/sfx/morse_last.wav"
    $ knock_caption("•     •     •          —     —     —          •     •     •")
    pause 5.5
    "Ba ngắn. Ba dài. Ba ngắn."
    "Anh không trả lời tôi. Anh thậm chí không nói với tôi."
    "Anh vẫn đang gọi một người nào đó. Bất kỳ ai. Trừ tôi."
    show kyle dead at sit with dissolve
    "Ngón tay nâng lên cho nhịp tiếp theo."
    pause 1.6
    "Nó không hạ xuống."
    stop amb fadeout 2.0
    pause 1.5
    play sound "audio/sfx/snuff.wav"
    scene black with Dissolve(.5)
    $ quick_menu = False
    pause 2.5
    play sound "audio/sfx/cough.wav"
    centered_big "Đèn..."
    centered_big "Không sao. Đằng kia có gió. Tôi nghe thấy gió. Lối ra ở đằng kia."
    play sound "audio/sfx/grind.wav"
    centered_big "Tôi chỉ cần bám theo bức tường."
    centered_big "Đó không phải lỗi của tôi..."
    centered_big "{size=-8}{color=#a89878}Đó không phải lỗi của tôi...{/color}{/size}"
    centered_big "{size=-16}{color=#6b5f4c}Đó không phải...{/color}{/size}"
    window hide
    pause 3.0
    jump s12

## Cảnh 12 · Hậu sự -------------------------------------------------------------------------
label s12:
    call chapter("Bảy tháng sau", "Hồ sơ hiện trường. Hội Mạo Hiểm Furedia", 0, 4, "bw", after=True)
    $ quick_menu = True
    play amb "audio/amb/tomb.wav" fadein 3.0
    scene bg hall_cold at bg_slow
    show dust
    show layer master:
        matrixcolor SaturationMatrix(0.0)
    with slowdis

    e1 "Ghi đi. Lăng Bạc Phai, đại sảnh. Phong ấn cửa ngoài đã tự rã. Chúng ta không phải phá gì cả. Đẩy là mở."
    e2 "Tự rã ạ? Vậy nếu họ đợi thêm..."
    e1 "Bảy tháng. Không ai đợi được bảy tháng. Ghi tiếp."
    e1 "Không có dấu vết quái vật. Không có dấu hiệu xâm nhập. Mọi thương tích trong lăng này đều do cạm bẫy, hoặc do người."
    $ _i_kyle = "Tựa vách đá, dưới một tấm áo choàng. Hai chân nát. Băng ở đầu gối quấn chặt bất thường.\n\nTay phải còn giữ nguyên tư thế: một ngón nhấc lên. Nền đá dưới ngón tay mòn thành vết lõm."
    $ _i_sylva = "Nằm cạnh thi thể thứ nhất, tay đặt trên má người kia. Bát gỗ khô, cặn bạc độc thảo.\n\n" + ("Trong ống tay áo có bốn rễ giảm đau chưa dùng." if sylva_hid_medicine else "Túi thuốc rỗng, xếp rất ngăn nắp.") + (" Có một mẩu giấy gấp tư trong lòng bàn tay." if orin_left_note else "")
    $ _i_bram = "Ngồi tựa cột, hai tay bị trói phía trước. Một vết đâm, lưỡi mỏng. Không có dấu hiệu chống cự.\n\n" + {"orin": "Vệt sáp xanh ở tay trái. Các ngón tay khép lại như đang nắm tay một đứa trẻ.", "kyle": "Vệt sáp xanh ở tay trái. Mặt quay về phía góc nơi có thi thể thứ nhất.", "sylva": "Vệt sáp xanh ở tay trái. Có người đã đắp một chiếc khăn thêu hoa lên vai ông."}.get(bram_last, "Vệt sáp xanh ở tay trái.")
    $ _i_orin = "Kẹt trong ngách bẫy phía tây. Còn rất trẻ. Thi thể không nguyên vẹn. Phần thiếu không phải do bẫy.\n\nBộ móc khóa vẫn cầm trong tay, thiếu hai cái."
    $ _i_pouch = "Rách nát. Bên trong chỉ có tro.\n\nChỗ ngồi của người thứ năm. Không có người thứ năm."
    $ _i_book = "Mười bốn trang. Tám trang đầu của người chép trẻ tuổi, câu nào cũng mở đầu bằng \"Cháu xin lỗi\". Các trang sau là một nét chữ khác, rất đẹp.\n\nCâu cuối cùng: " + {"hero": "\"Tôi đã bảo vệ Kyle đến hơi thở cuối cùng.\"", "shared": "\"Chúng tôi đều có lỗi.\"", "truth": "\"Tôi đã cắt giảm phần ăn của chính mình để nhường mọi người.\" Sau hai chữ \"đã cắt\" có một vệt mực rất đậm, như thể ngòi bút đã dừng ở đó rất lâu."}[page14]
    call puzzle_examine("Hồ sơ hiện trường", "Bốn thi thể. Hai vật chứng. Xem từng mục.", [
        ("images/chara/kyle_dead.webp", "Thi thể 1", _i_kyle),
        ("images/chara/sylva_shade.webp", "Thi thể 2", _i_sylva),
        ("images/chara/bram_shade.webp", "Thi thể 3", _i_bram),
        ("images/chara/orin_shade.webp", "Thi thể 4", _i_orin),
        ("images/items/pouch.webp", "Túi không gian", _i_pouch),
        ("images/items/ledger.webp", "Cuốn sổ", _i_book)], "page_wide")
    e2 "Theo cuốn sổ này thì có một người đã cố cứu tất cả."
    e1 "Cậu tin không?"
    e2 "Chữ viết đẹp lắm ạ."
    e1 "Ừ."
    if trust >= 6:
        e2 "Nhưng ở mép trang tám có ai đó vẽ một bông hoa. Trông như con sứa. Tôi... không hiểu sao tôi cứ nhìn nó mãi."
    elif guilt >= 5:
        e2 "Lạ thật. Ở lề các trang sau có những vạch đếm. Như có người ngồi đếm phần ăn của từng người khác, chứ không phải của mình."
    pause .5
    e2 "Trưởng đoàn. Phía này."
    scene bg wall_hands at bg_slow
    show dust
    with slowdis
    "Họ giơ đèn lên. Những ngọn đèn đời mới, sáng trắng, không rung."
    "Trên bức tường phía bắc có năm dấu tay bằng máu. Chúng kéo dài về phía cuối hành lang, nơi bản đồ không vẽ gì hết. Ở đó chỉ có đá đặc."
    e2 "Của người thứ năm ạ? Anh ta mò đường ra?"
    e1 "..."
    "Trưởng đoàn đặt bàn tay mình lên dấu thứ nhất, rồi dấu thứ hai. Rồi rụt tay lại."
    e1 "Ghi đi. Năm dấu."
    e1 "Năm cỡ tay khác nhau."
    pause 1.0
    "Không ai nói gì trên suốt quãng đường trở ra."
    "Người chép sử là người cuối cùng rời đại sảnh. Cậu dừng lại ở ngưỡng cửa, nghiêng đầu."
    e2 "Trưởng đoàn có nghe thấy không? Hình như có nước nhỏ giọt."
    stop amb fadeout 1.0
    pause 1.0
    play sound "audio/sfx/morse_SOS.wav"
    $ knock_caption("• • •   — — —   • • •")
    window hide
    pause 3.6
    $ quick_menu = False
    show layer master
    scene black with slowdis
    pause 1.5
    centered_big "{i}\"Nhật ký dừng lại ở trang 14.\nKhông tìm thấy xác của người thứ năm,\nnhưng trên tường có năm dấu tay bằng máu.\"{/i}"
    window hide
    $ persistent.finished = True
    $ renpy.save_persistent()
    play music "audio/music/title.wav" fadein 3.0
    call screen credits
    return

screen credits():
    modal True
    add "#050406"
    vbox:
        align (.5, .5) spacing 26
        add "images/ui/logo.webp" zoom .6 xalign .5 at fade_in(.5, 2.0)
        text "Hầm Mộ Bạc Phai" size 34 color "#e6d6b4" xalign .5 at fade_in(1.5, 1.5)
        null height 10
        text "Kyle · Veyra · Orin · Sylva · Bram" size 28 color "#a08d74" xalign .5 at fade_in(2.5, 1.5)
        text "Thuộc thế giới Dungeon Explorers" size 24 color "#7d6c58" xalign .5 at fade_in(3.2, 1.5)
        null height 10
        text "\"Những trang rời\" đã mở ở màn hình chính." size 24 color "#c9a878" xalign .5 at fade_in(4.5, 1.5)
        textbutton "Rời khỏi lăng" style "pz_button" text_style "pz_button_text" xalign .5 action Return() at fade_in(5.0, 1.0)
