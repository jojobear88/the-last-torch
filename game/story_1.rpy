## HỒI I — SỰ SỤP ĐỔ CỦA BỀ MẶT ####################################################

## Cảnh 1 · Ngày 12, đêm · Veyra ---------------------------------------------------
label s01:
    call chapter("Ngày thứ mười hai", "Đêm", 12, 3, "red")
    play amb "audio/amb/tomb.wav" fadein 3.0
    play knock "audio/amb/knock.wav" fadein 4.0
    scene bg hall_red at bg_slow
    show flicker at flick(.5, .72, 1.3, .22)
    show vignette pulse
    with slowdis
    $ knock_caption("• • •   — — —   • • •")
    pause 1.5

    "Đèn vẫn sáng."
    "Chừng nào đèn còn sáng, chúng tôi vẫn là một đội."
    "Tôi tự nhắc mình câu đó mỗi tối, trước khi vặn bấc xuống thêm một nấc. Mảnh ma thạch trong lồng đèn giờ chỉ bằng móng tay. Nó thắp sáng, và nó lọc khí độc. Khi nó tắt, cả hai việc đó cùng dừng lại."
    "Mười bốn ngày. Tôi đã tính rất kỹ. Hôm nay là ngày thứ mười hai."
    play sound "audio/sfx/cough.wav"
    show veyra blood at pc
    v "Mọi người nghỉ đi. Tôi canh đèn."
    "Không ai trả lời. Họ mệt. Tôi hiểu."
    "Tôi là Veyra. Pháp sư của đội. Từ sau vụ sập, tôi cũng là người chia khẩu phần, giữ đèn, giữ túi, giữ cho mọi người đừng hóa điên. Tôi không xin những việc đó. Phải có ai đó làm."
    hide veyra
    show bram bound at pl
    with dissolve
    "Bram ngồi tựa cột, hai tay bị trói quặt ra trước. Tôi không muốn trói một ông già. Nhưng chiều nay lão đã lao vào tôi."
    "Lão ăn cắp lương thực. Lão giấu chuyện về Orin. Rồi lão tấn công tôi. Mọi chuyện diễn ra đúng theo thứ tự đó."
    v "Ngủ đi, Bram. Sáng mai ta nói chuyện lại, đàng hoàng."
    "Đầu lão gục xuống ngực. Lão ngủ rất say."
    "Trên bàn tay trái của lão có một vệt sáp xanh. Tôi không nhìn nó lâu."
    hide bram
    show sylva hollow at pr
    with dissolve
    "Sylva ngồi bên kia bếp, ôm đầu gối. Cô ấy không nhìn tôi, nhưng tôi biết cô ấy đang nghe."
    v "Em ăn chút gì chưa?"
    s "Em không đói."
    v "Em nói vậy từ hôm kia rồi."
    show sylva hollow at pr with hpunch
    play sound "audio/sfx/retch.wav"
    "Cô ấy nhìn cái lồng đèn trên tay tôi, rồi quay mặt vào tường nôn khan. Khí độc. Người gầy thường ngấm nhanh hơn."
    "Sylva là người duy nhất hiểu tôi. Cô ấy luôn đứng sau ủng hộ tôi, kể cả khi không nói ra. Nếu không có tôi, cô ấy đã gục từ lâu."
    v "Có anh ở đây rồi."
    s "...Vâng."
    hide sylva
    scene bg corner_red at bg_slow
    show vignette pulse
    show kyle blind at sit
    with dissolve
    "Và đây là Kyle."
    "Đội trưởng. Người mở đường. Hai chân anh nát dưới đá từ ngày đầu tiên, mắt anh không còn thấy gì. Bụi đá nóng đốt hỏng cổ họng anh, nên anh cũng gần như không nói được nữa."
    "Tôi quỳ xuống, chỉnh lại tấm áo choàng trên người anh."
    v "Tôi vẫn giữ kỷ luật, Kyle ạ. Đúng như anh sẽ làm. Không ai bị bỏ lại cả."
    k "..."
    "Môi anh mấp máy. Chẳng có âm thanh nào."
    v "Tôi biết anh nghĩ gì về hôm đó. Tôi cũng nghĩ về nó mỗi đêm."
    v "Tôi đã cố giữ tay anh lại.{w=.9}{nw}"
    $ glitch(.12)
    "{cps=0}Tôi đã buông tay.{/cps}{w=.28}{nw}"
    $ glitch(.1, snd=False)
    v "Tôi đã cố giữ tay anh lại."
    "Tôi nói vậy, và đúng là như vậy."

    "Trong góc này, tiếng động nghe rõ hơn. Tách... tách tách... xoẹt."
    $ knock_caption("• • •   — — —   • • •")
    "Nước nhỏ giọt. Hầm mộ nào cũng có nước ngấm qua vách. Lạ một điều là vách ở đây khô."
    "Cạnh chỗ Kyle nằm còn nửa bát nước. Phần của anh ấy."
    menu:
        "Nâng đầu Kyle dậy, cho anh uống":
            $ gave_kyle_water = True
            $ trust += 1
            "Tôi nâng đầu anh lên. Nước chảy ra khỏi mép nhiều hơn là chảy vào. Nhưng tôi đã làm. Tôi muốn ai đó nhớ rằng tôi đã làm."
        "Để dành. Anh ấy có nuốt được đâu":
            $ guilt += 1
            "Tôi đổ phần nước vào bình chung. Cứu người còn cứu được. Kyle sẽ hiểu. Chính anh đã dạy tôi như thế, hoặc đại loại như thế."
        "Tự uống. Người canh đèn phải tỉnh táo":
            $ guilt += 2
            $ hunger += 1
            "Tôi uống cạn. Nếu tôi gục, đèn tắt, tất cả cùng chết. Đây là việc có trách nhiệm nhất tôi có thể làm."
    "Khi tôi đặt bát xuống, tiếng nước nhỏ giọt ngừng lại."
    stop knock fadeout .3
    pause 1.2
    "Tôi đứng im rất lâu."
    play knock "audio/amb/knock.wav" fadein 1.0
    $ knock_caption("• • •   — — —   • • •")
    "Rồi nó lại bắt đầu."
    v "Chỉ là nước thôi."
    v "Để tôi kể cho anh nghe chuyện khác nhé, Kyle. Chuyện hồi mọi người còn vui."
    jump s02

## Cảnh 2 · Ngày 3, chiều · Veyra (ký ức giả) ----------------------------------------
label s02:
    call chapter("Ngày thứ ba", "Chiều", 3, 0, "warm")
    play music "audio/music/memory.wav" fadein 2.0
    play amb "audio/amb/fire.wav" fadein 1.0
    scene bg hall_warm at bg_slow
    show flicker at flick(.5, .68, 1.7, .3)
    show embers
    with flash_white

    "Lửa cháy đượm. Nồi súp sôi lục bục. Tôi nhớ rõ mùi hành khô và thịt muối."
    show kyle at pl
    show bram at pr
    with dissolve
    b "Đứa nào lại bỏ cả vốc muối vào đây? Ta già rồi, thận ta không phải bằng sắt."
    k "Bác Bram nêm đấy chứ ai."
    b "Ta nêm một vốc. Đây là hai vốc."
    show orin at pc
    o "Dạ... cháu tưởng bác quên."
    "Kyle phá lên cười. Tiếng cười của anh lúc nào cũng to, dội từ vách này sang vách kia."
    k "Ghi vào sổ đi, Orin. Ngày thứ ba, đội thám hiểm suýt chết vì mặn."
    o "Cháu ghi thật đấy nhé."
    "Cậu nhóc ghi thật. Orin ghi mọi thứ: số suất ăn, số bậc thang, câu nói đùa của từng người. Cậu tin rằng chỉ cần ghi đủ, Hội Mạo Hiểm sẽ đọc, và năm cái tên sẽ được khắc lên bảng đồng ở sảnh lớn."
    show item ledger at item_show
    $ add_clue("ledger")
    pause .8
    hide item with dissolve
    b "Tiền thưởng lần này chia năm. Phần ta, ta mua cái lò rèn, rồi ngồi đó chửi khách đến chết."
    k "Còn cháu sẽ sửa mái nhà cho mẹ. Orin?"
    o "Cháu... chưa nghĩ ra. Chắc cháu mua một bộ móc khóa tử tế. Bộ này của ông thầy cũ, gãy mất hai cái."
    b "Mua đôi giày trước đã, thằng út ngốc."
    "Orin cười, tay mân mê mặt dây trên cổ. Một miếng đồng thau, ở giữa là dấu sáp màu xanh. Cậu có thói quen miết ngón cái lên đó mỗi khi ngượng."
    show item pendant at item_show
    $ add_clue("pendant")
    pause .8
    hide item with dissolve
    v "Của ai tặng cậu thế?"
    o "Của mẹ cháu ạ. Dấu niêm thư của nhà cháu. Mẹ bảo khi nào nhớ nhà thì ấn nó vào sáp, gửi về, khỏi cần viết gì."
    v "Cậu đã gửi lần nào chưa?"
    o "Chưa ạ. Cháu định xong chuyến này mới gửi."
    hide bram
    hide kyle
    show sylva at pr
    with dissolve
    "Sylva quay lại từ chỗ túi thuốc. Orin đứng bật dậy, suýt đá đổ cái nồi."
    o "Chị Sylva. Cái này... cho chị. Khăn cũ của chị rách rồi."
    show item kerchief at item_show
    $ add_clue("kerchief")
    pause .8
    hide item with dissolve
    s "Hoa gì đây em?"
    o "Dạ, hoa lưu ly. Trông hơi giống con sứa."
    s "Đẹp lắm. Cảm ơn em."
    "Tay cô chạm nhẹ lên vai cậu, đúng một nhịp. Cái chạm của người quen dỗ bệnh nhân. Mặt Orin đỏ tới tận chóp tai."
    "Nhưng mắt Sylva lướt qua vai cậu, sang phía bên kia đống lửa. Sang Kyle."
    "Tôi thấy. Tôi luôn thấy những chuyện như vậy."
    hide orin with dissolve
    show sylva at pcr
    show veyra at pcl
    with move
    "Lúc những người khác dọn chỗ ngủ, tôi đến ngồi cạnh cô."
    v "Chuyện hôm trước, ở trại ngoài lăng. Em đã nói với anh ấy rồi, đúng không?"
    s "...Anh nghe thấy à?"
    v "Anh đoán. Trông em như người vừa tự khâu vết thương của mình vậy."
    s "Anh ấy từ chối. Rất tử tế. Anh ấy bảo đội trưởng không được phép có một người quan trọng hơn bốn người còn lại."
    menu:
        "\"Anh ấy không biết trân trọng em.\"":
            $ guilt += 1
            v "Kyle không biết trân trọng em. Anh ấy nhìn ai cũng như nhìn một vị trí trong đội hình."
            s "Đừng nói thế. Anh ấy là người tốt."
            v "Anh có bảo là không đâu. Anh chỉ thấy em xứng đáng được nhìn kỹ hơn."
        "\"Em muốn nói thì anh nghe.\"":
            $ trust += 1
            v "Em không cần kể. Nhưng nếu muốn nói, anh nghe."
            s "Anh lúc nào cũng nghe nhỉ."
            v "Pháp sư mà. Nghề của anh là đọc những thứ người khác bỏ qua."
        "(Chỉ ngồi im cạnh cô)":
            "Tôi không nói gì. Im lặng đúng lúc đáng giá hơn mọi lời an ủi. Người ta sẽ tự lấp đầy nó bằng thứ họ muốn nghe."
            s "...Cảm ơn anh."
    "Từ hôm đó, cô kể với tôi nhiều hơn. Tôi trở thành chỗ dựa của cô. Chuyện tự nhiên là vậy."
    hide sylva with dissolve
    show veyra at pc with move
    "Tối ấy, tôi trải bản đồ cổ ngữ ra bên lửa. Giấy da đã rách thành chín mảnh trong túi. Tôi ghép lại, chỉ để cho đầu óc bận rộn."
    call puzzle_map
    scene bg hall_warm
    show flicker at flick(.5, .68, 1.7, .3)
    show veyra at pc
    with dissolve
    "Đại sảnh ở giữa. Ngách bẫy phía tây. Phòng chôn cất phía nam, khoanh đỏ, nơi có Trái Tim Ma Thạch."
    "Và những nét gạch rất nhỏ chỗ vòm cửa: ký hiệu của trần treo, của chốt giữ. Chỉ một sợi dây đồng. Người xưa cẩu thả thật."
    show kyle at pr
    k "Vẫn chưa ngủ à, Veyra?"
    v "Xem lại đường về thôi."
    k "Có cậu giữ bản đồ, tôi yên tâm."
    "Anh vỗ vai tôi rồi đi về phía chỗ nằm. Tôi nhớ tiếng giày sắt của anh nện trên đá. Từng bước. Chắc nịch."
    $ glitch(.14, .7)
    "Từng bước."
    "..."
    "Ngày thứ ba. Kyle đi về phía chỗ nằm."
    stop music fadeout .4
    pause .8
    "Đúng là như vậy mà."
    jump s03

## Cảnh 3 · Ngày 9, tối · Orin ---------------------------------------------------------
label s03:
    call chapter("Ngày thứ chín", "Tối · Orin", 9, 1, "cold")
    play amb "audio/amb/tomb.wav" fadein 2.0
    play knock "audio/amb/knock.wav" fadein 5.0
    scene bg hall_cold at bg_slow
    show flicker at flick(.5, .72, 1.0, .12)
    show dust
    with slowdis

    "Cháu xin lỗi."
    "Mình viết câu đó ở đầu mỗi trang, từ trang thứ hai. Mình không biết viết cho ai. Cho chú Kyle, chắc vậy."
    "Mình là đạo tặc của đội. Việc của mình là tìm bẫy. Mình đã gõ hết hành lang, đã giơ ngón cái, đã nói \"sạch\". Rồi trần nhà sập xuống chân chú ấy."
    show veyra blood at pcr
    "Chú Veyra là người chỉ cho mình thấy mình sai ở đâu. Ngay ngày đầu tiên, khi bụi còn chưa lắng, chú nắm chặt vai mình."
    v "Cậu là đạo tặc. Cậu nói cái hành lang đó sạch bẫy rồi mà?"
    v "Nếu cậu không bỏ sót chốt dây đó, chân Kyle đâu có nát."
    "Chú không quát. Chú chỉ có vẻ thất vọng. Như thế còn tệ hơn."
    "Mình nhớ là mình đã kiểm tra sợi dây. Mình nhớ nó còn nguyên. Nhưng chú Veyra đọc được chữ cổ, còn mình thì mới vào nghề. Chắc mình nhớ nhầm."
    hide veyra with dissolve
    "Tối nay bác Bram ngủ sớm. Chú Veyra đọc cuộn trục an thần cho cả nhà, và bác ngủ lịm đi, ngáy như kéo bễ. Chú Kyle cũng nằm yên. Chỉ có tiếng nước nhỏ giọt."
    $ knock_caption("• • •   — — —   • • •")
    "Ba ngắn. Ba dài. Ba ngắn."
    "Nghe quen quen."
    show sylva at pc
    "Chị Sylva thay băng cho mình. Hôm qua mình trượt tay, đục cứa vào lòng bàn tay trái. Chị khâu năm mũi, thắt nút hai vòng rồi quấn ngược lại một vòng. Chị bảo đó là nút của riêng chị, cả Furedia không ai thắt kiểu ấy."
    s "Đừng để ướt. Có đau không?"
    o "Dạ không."
    s "Nói dối dở lắm, em."
    "Chị cười, nhưng mắt không cười. Mấy hôm nay chị ít nói. Hình như chị giận. Chú Veyra bảo chị giận mình vì chuyện chú Kyle. Chị chỉ không nói ra thôi."
    menu:
        "Hỏi thẳng chị có giận mình không":
            o "Chị Sylva... chị có giận em không?"
            "Chị dừng tay. Chị nhìn qua vai mình, về phía chú Veyra đang ngồi lau đèn."
            s "...Em nghỉ đi."
            "Thế là có rồi."
        "Hỏi chị về vết bầm trên cổ tay chị":
            $ trust += 1
            o "Tay chị làm sao thế ạ?"
            "Chị kéo tay áo xuống rất nhanh."
            s "Chị va vào đá thôi."
            "Vết bầm có hình năm ngón tay. Nhưng mình đoán sai hoài. Chắc lần này cũng sai."
        "Không hỏi gì cả":
            "Mình không hỏi. Hỏi ra câu trả lời thì còn sợ hơn."
    hide sylva with dissolve
    show veyra blood at pc
    v "Orin. Ra đây với tôi một lát."
    scene bg corridor at bg_slow
    show dust
    show veyra blood at pcr
    with fade_long
    "Chú dẫn mình tới cái khe phía tây. Hẹp tới mức chú phải nghiêng vai mới đứng lọt. Bên trong, gió thổi ra lạnh ngắt và có mùi nấm."
    v "Tôi đọc xong bia đá rồi. Bên trong có cơ chế mở cửa thoát hiểm. Chỉ có đôi tay của đạo tặc mới gỡ được."
    o "Cửa... thoát ạ? Thật ạ?"
    v "Tôi không muốn bắt cậu đi. Cậu đã chịu đủ rồi. Nhưng Bram thì quá to, tôi thì không biết gỡ bẫy, còn Kyle..."
    "Chú để câu nói lửng ở đó."
    v "Kyle không trụ được lâu nữa đâu."
    v "Cậu không muốn Sylva phải nhìn cả đội chết đói, đúng không?"
    "Ngực mình thắt lại."
    v "Nếu cậu không gỡ được cái bẫy đó, thuốc của cô ấy cũng chẳng cứu nổi ai."
    o "Cháu đi. Cháu làm được mà."
    o "Chú Veyra... nếu cháu làm xong việc này, chị Sylva có hết giận không?"
    v "Chắc chắn rồi."
    "Chú trả lời nhanh lắm."
    menu:
        "Gọi bác Bram dậy, báo với bác một tiếng":
            $ orin_told_bram = True
            $ trust += 1
            o "Để cháu báo bác Bram một câu ạ."
            v "Lão vừa mới ngủ được. Cậu muốn lão lo thêm sao?"
            "Mình chạy về, lay vai bác. Bác không tỉnh. Bác ngủ sâu tới mức lạ lùng. Mình thì thầm vào tai bác: \"Cháu vào ngách phía tây.\""
            "Mí mắt bác giật một cái. Chắc bác không nghe thấy."
        "Để lại một dòng trong sổ cho chị Sylva":
            $ orin_left_note = True
            $ trust += 1
            "Mình xé một góc giấy, viết: \"Em đi mở cửa. Chị đừng giận nữa nhé.\" Rồi nhét vào ngăn ngoài túi thuốc của chị."
            "Mình định vẽ thêm bông lưu ly, nhưng lần này trông vẫn giống con sứa."
        "Đi luôn, kẻo hết can đảm":
            "Mình siết dây lưng, thử lại bộ móc. Thiếu hai cái gãy. Không sao."
    "Chú buộc sợi thừng quanh bụng mình, thắt nút chắc chắn. Đầu kia chú quấn vào tay."
    v "Có gì tôi kéo cậu ra."
    play sound "audio/sfx/grind.wav"
    scene bg niche at bg_slow
    show flicker at flick(.52, .75, .9, .2)
    with dissolve
    $ renpy.music.set_volume(.35, 1.0, channel="knock")
    "Bên trong chật như cổ họng. Gai sắt chìa ra hai bên vách. Mình thở bằng nửa phổi. Mình bò, và đếm: bốn, năm, sáu sải tay."
    "Có tiếng gọi đằng sau. Rất xa. Hình như là tên mình."
    o "Dạ?"
    "Không ai đáp. Chắc là gió."
    "Rồi đèn rọi vào một tấm sắt trên vách. Năm chốt. Cũ, nhưng không rỉ. Có người từng rất quan tâm tới việc chúng phải hoạt động."
    call puzzle_lock
    scene bg niche
    show flicker at flick(.52, .75, .8, .17)
    with dissolve
    play sound "audio/sfx/clank.wav"
    "Năm chốt cùng khớp. Mình nghe thấy tiếng \"cạch\" ngọt nhất đời mình."
    o "Được rồi! Chú Veyra ơi, được rồi! Cháu làm được..."
    "Tấm sắt trượt sang bên. Phía sau không có cửa nào hết."
    "Chỉ có một dòng chữ khắc trên đá, bằng chữ thường, để ai cũng đọc được."
    "{i}Kẻ khéo tay nhất sẽ mở được chốt này. Hãy để hắn ở lại hầu ta.{/i}"
    stop knock
    pause .6
    "Mình đã làm đúng. Lần này mình làm đúng hết."
    play sound "audio/sfx/spike.wav"
    if not persistent.calm_fx:
        show layer master at quake
    scene black with flash_red
    pause .9
    play sound "audio/sfx/clank.wav"
    pause 1.0
    show layer master
    scene bg niche
    show vignette
    show orin hurt at pc
    with slowdis
    play sound "audio/sfx/heart.wav"
    "Lạ thật. Không đau như mình tưởng. Chỉ thấy lạnh, bắt đầu từ chân."
    o "Chú... chú Veyra. Kéo... kéo cháu với."
    "Sợi thừng căng lên."
    "Mình thấy ánh đèn của chú ở đầu khe. Nó dừng lại. Nó soi vào mình. Rất lâu."
    o "Cháu thấy chú rồi. Cháu ở đây ạ."
    play sound "audio/sfx/cut.wav"
    "Sợi thừng chùng xuống."
    "..."
    play sound "audio/sfx/grind.wav"
    "Rồi phiến đá ở cửa khe sập xuống, nửa chừng thì kẹt lại. Còn chừa một vệt sáng mỏng như sợi chỉ. Chắc cơ quan cũ hỏng. Chắc chú đi gọi mọi người."
    "Chú đi gọi mọi người."
    "Mình miết ngón cái lên dấu sáp. Mặt đồng thau ấm dần theo tay. Mẹ bảo không cần viết gì cả."
    "Mình gõ xuống đá. Ba ngắn. Ba dài. Ba ngắn. Giờ mình nhớ ra nghe thấy nó ở đâu rồi."
    play sound "audio/sfx/morse_SOS.wav"
    $ knock_caption("• • •   — — —   • • •")
    "Ở ngoài kia, tiếng nước nhỏ giọt ngừng một chút."
    "Rồi nó đáp lại."
    scene black with slowdis
    pause 1.0
    $ renpy.music.set_volume(1.0, 0, channel="knock")
    jump s04
