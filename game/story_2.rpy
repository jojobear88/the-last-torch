## HỒI II — NHỮNG VẾT RẠN TRONG TRÍ NHỚ ##############################################

## Cảnh 4 · Ngày 1, sáng · Kyle ---------------------------------------------------------
label s04:
    call chapter("Ngày thứ nhất", "Sáng · Kyle", 1, 0, "day")
    play music "audio/music/memory.wav" fadein 3.0 volume .7
    scene bg gate at bg_slow
    show dust
    with flash_white

    "Trời hôm đó đẹp. Tôi nhớ mình đã nghĩ: trời đẹp thế này mà lại chui xuống đất."
    show bram at pl
    show orin at pr
    b "Cái cổng này có mùi như nách ông nội ta."
    o "Cháu ghi câu đó vào sổ được không ạ?"
    b "Ghi. Ghi cả tên ông nội ta vào."
    hide bram
    hide orin
    show kyle at pc
    with dissolve
    "Tôi là Kyle. Hai mươi năm làm tiền phong, mười một năm làm đội trưởng. Tôi chưa để mất ai dưới lòng đất. Người ta hay nhắc điều đó như một lời khen. Tôi thì nghe như một món nợ chưa đến hạn."
    k "Nghe này. Đây là một cuộc khảo sát niêm phong, không phải đi càn. Lăng của lãnh chúa Bạc Phai chưa ai mở. Dưới đó không có quái vật, và cũng không có lối ra thứ hai."
    k "Vào, lấy Trái Tim Ma Thạch, ra. Mỗi người biết việc của mình. Ai thấy gì lạ thì nói. Thấy ngớ ngẩn cũng nói."
    show veyra at pr
    show kyle at pl
    with move
    v "Lương thảo chung tôi giữ cả trong túi không gian lớn. Túi riêng của mọi người nhẹ cho dễ đi. Mười ngày, dư dả."
    k "Cậu tự xếp túi à?"
    v "Tự tay tôi."
    "Túi không gian thời này chẳng phải phép màu gì. Da thú, chỉ bạc, vài hàng cổ ngữ. Mang được nhiều, nhưng đồ bên trong vẫn ôi, nước vẫn cạn. Và chỉ người khắc ấn mới mở được."
    "Tôi tin cậu ấy. Chúng tôi quen nhau chín năm."
    hide veyra
    show orin at pr
    with dissolve
    "Trước khi vào, tôi gọi thằng bé Orin ra một góc."
    k "Tay run à?"
    o "Dạ... một chút ạ. Chú có bao giờ sợ không?"
    k "Lúc nào cũng sợ. Đưa tay đây, chú dạy cho cái này."
    "Tôi gõ lên vách đá. Ba ngắn. Ba dài. Ba ngắn."
    play sound "audio/sfx/morse_SOS.wav"
    k "Mã của lính tiền phong. Gõ là ngắn, cào là dài. Dưới lòng đất, tiếng người bị đá nuốt mất, nhưng tiếng gõ thì đi rất xa. Cái này nghĩa là \"cứu tôi\"."
    o "Nếu cháu gõ thì chú sẽ tới ạ?"
    k "Ở đâu chú cũng tới."
    $ add_clue("knock")
    "Thằng bé chép cả bảng mã vào sổ, lưỡi thè ra bên mép. Tôi thấy lòng nhẹ đi. Trẻ con mà ghi chép như thế thì sẽ sống lâu."
    hide orin
    show sylva at pr
    with dissolve
    "Rồi Sylva đi ngang qua tôi. Cô gật đầu, đúng phép tắc, và không dừng lại."
    "Hai đêm trước, ở trại, cô đã nói một điều mà tôi biết từ lâu. Tôi trả lời như một đội trưởng phải trả lời."
    menu:
        "Gọi cô lại, xin lỗi vì cách mình đã nói":
            $ trust += 1
            k "Sylva. Chuyện hôm nọ, tôi nói hơi cứng."
            s "Anh nói rõ ràng mà. Rõ ràng là tốt."
            k "Tôi không muốn cô nghĩ là..."
            s "Em không nghĩ gì cả, đội trưởng."
            "Cô chỉnh lại quai túi thuốc. Bàn tay cô vững như mọi khi. Chỉ có giọng là không."
        "Giữ khoảng cách. Đang làm nhiệm vụ":
            "Tôi để cô đi. Tôi nghĩ: xong chuyến này sẽ nói chuyện cho đàng hoàng."
            "Tôi có cả một danh sách dài những việc để sau chuyến này."
    "Tôi thấy Veyra ghé tai cô nói gì đó. Cô khẽ cười. Tôi mừng vì có người ở bên cô."
    hide sylva
    hide kyle
    scene bg corridor_day at bg_slow
    show dust
    with fade_long
    "Lăng mộ khô ráo và im lặng. Orin đi trước, gõ từng phiến đá, ghé tai nghe. Bram theo sau, khiên giơ sẵn."
    show orin at pc
    o "Hành lang sạch ạ! Có một dây chốt bằng đồng ở vòm cửa phòng chôn cất. Còn nguyên. Mình đừng đụng vào là được."
    k "Giỏi lắm."
    "Cậu giơ ngón cái, cười toe toét."
    hide orin
    show kyle at pc
    with dissolve
    "Trước cửa phòng chôn cất, tôi dừng lại."
    "Lớp nhựa thông niêm quanh khung cửa đã nứt. Ở chỗ thấp nhất, sát chân tường, có ai đó đã cạo nó đi. Vết cạo còn mới. Vẫn còn dính."
    "Orin không cao tới mức phải cúi xuống chỗ đó. Bram thì không bao giờ cúi."
    k "Ai đã đụng vào đây?"
    show veyra at pr
    show kyle at pl
    with move
    v "Chuột thôi. Hoặc nhựa khô tự bong. Anh lo xa quá."
    menu:
        "\"Dừng lại. Kiểm tra hết một lượt nữa.\"":
            k "Kiểm tra lại. Từ đầu."
            v "Kyle. Mặt trời xuống là khí độc dâng. Ta có hai giờ. Kiểm tra lại thì mất ba."
            "Cậu ấy nói đúng. Cậu ấy luôn nói đúng về những chuyện như thế. Đó là lý do tôi mang cậu ấy theo."
        "\"Có thể cậu đúng.\"":
            $ guilt += 1
            "Chín năm. Có những người mà mình thôi không kiểm tra nữa. Người ta gọi đó là tin tưởng. Tôi thì nghĩ, có khi chỉ là lười."
    v "Bài minh trên cửa có năm ấn. Tôi đọc, anh ấn. Như mọi khi."
    call puzzle_sigil
    stop music fadeout 3.0
    scene bg chamber at bg_slow
    show dust
    with fade_long
    play sound "audio/sfx/grind.wav"
    "Cửa mở. Và chúng tôi nhìn thấy nó."
    show orin at pr
    o "Đẹp quá..."
    show bram at pl
    b "Thứ gì đẹp mà để không thế này thì đều là mồi."
    "Trái Tim Ma Thạch, to bằng nắm tay, tỏa ánh tím nhạt lên cỗ quan tài. Người ta nói nó có thể thắp sáng cả một vùng đất. Hai sợi dây đồng chạy từ bệ đá ra vòm cửa."
    hide bram
    hide orin
    with dissolve
    "Tôi bước lên. Tôi vẫn đang nghĩ về vết cạo ở chân tường."
    "Thấp. Mới. Do một con dao rất mỏng."
    "Tôi định quay lại. Tôi đã mở miệng ra để nói."
    play sound "audio/sfx/cut.wav"
    pause .7
    "Tách."
    play sound "audio/sfx/collapse.wav"
    if not persistent.calm_fx:
        show layer master at quake
    scene bg chamber_fall
    show dust
    with flash_white
    pause 1.6
    show layer master
    x "Kyle!"
    x "Chú Kyle ơi!"
    "Bụi nóng như lửa. Tôi nuốt nó vào. Nó đốt từ mắt xuống cổ."
    "Có một bàn tay nắm lấy tay tôi. Chặt. Tôi nhớ là rất chặt."
    scene black with slowdis
    "Rồi không còn nắm nữa."
    pause 1.0
    jump s05

## Cảnh 5 · Ngày 10, đêm · Sylva ------------------------------------------------------------
label s05:
    call chapter("Ngày thứ mười", "Đêm · Sylva", 10, 2, "violet")
    play amb "audio/amb/fire_weak.wav" fadein 2.0
    play knock "audio/amb/knock.wav" fadein 6.0
    scene bg corner_violet at bg_slow
    show flicker at flick(.76, .6, 1.1, .1)
    show dust
    with slowdis

    "Tôi đếm lại lần thứ ba. Tám cuộn băng, trong đó năm cuộn đã giặt. Hai nhúm lá cầm máu. Bốn rễ giảm đau. Nửa lọ cồn thảo mộc."
    "Và một nắm lá xanh gói giấy, tôi để riêng. Bạc độc thảo. Dùng ngoài da thì gây tê. Dùng sai cách thì ngủ luôn."
    "Đếm giúp tay tôi khỏi run."
    show sylva hollow at pr
    show kyle blind at sit_l
    with dissolve
    "Tôi thay băng cho Kyle. Thịt quanh đầu gối anh đã đổi màu. Phép trị thương của tôi không làm chân mọc lại được, nó chỉ ép vết thương khép miệng, và đau thấu xương. Anh chưa bao giờ kêu."
    k "Syl... va."
    s "Đừng nói. Cổ họng anh chưa lành."
    k "O... rin. Đâu?"
    "Tay tôi dừng lại."
    "Sáng nay Veyra nói với chúng tôi. Đêm qua Orin lẻn đi. Thằng bé chui qua khe nứt phía tây, một mình, bỏ mặc cả đội. Veyra đuổi theo mà chỉ giật lại được một mẩu thừng với ống tay áo."
    s "Em ấy đi rồi."
    k "Không. Không... phải. Veyra..."
    "Tôi siết mối băng."
    "Hơi chặt. Chặt hơn mức cần thiết."
    k "...!"
    s "Em xin lỗi. Em lỡ tay."
    "Tôi không lỡ tay."
    "Có một ý nghĩ tôi chưa nói với ai. Ngày trước anh nói tôi không được phép quan trọng hơn người khác. Giờ thì nước anh uống, chăn anh đắp, cơn đau của anh, tất cả đều nằm trong tay tôi. Anh cần tôi tới mức không quay mặt đi được."
    "Ý nghĩ đó ấm áp. Tôi muốn lấy kim khâu mồm nó lại."
    k "Nghe... đi. Tiếng... gõ..."
    "Tôi siết thêm một vòng."
    menu:
        "Đưa cho Kyle một rễ giảm đau":
            $ trust += 1
            "Tôi bẻ một rễ, nhai cho mềm rồi đặt dưới lưỡi anh. Vai anh chùng xuống. Còn ba."
            "Tôi nói với anh là còn nhiều lắm."
        "Nói là đã hết thuốc":
            $ sylva_hid_medicine = True
            $ guilt += 1
            s "Hết thuốc rồi, anh ạ. Cố chịu nhé."
            "Bốn cái rễ nằm trong ống tay áo tôi. Tôi không biết mình để dành cho ai. Cho lúc cuối cùng, chắc vậy."
    hide kyle
    show veyra blood at pl
    with dissolve
    "Veyra tới, mang theo cái khay gỗ. Mùi thịt nướng. Dạ dày tôi co lại, và tôi ghét nó vì điều đó."
    v "Của em. Thịt muối dưới đáy túi. Hôm kia tôi đã bảo còn sót một ít, mọi người có tin đâu."
    "Đúng là hôm Ngày 8 anh ấy có nói. Anh bảo phải mất một hai ngày, túi mới nhả ra những thứ kẹt ở nếp gấp."
    v "Ăn đi. Em phải khỏe. Em mà gục thì ai lo cho Kyle?"
    v "Anh ấy có bao giờ cảm ơn em chưa?"
    s "Anh ấy không nói được."
    v "Trước đây anh ấy nói được mà."
    "Anh vén lọn tóc dính trên má tôi. Tay kia nắm lấy cổ tay tôi, đúng chỗ còn bầm. Không mạnh. Chỉ để tôi nhớ."
    v "Ở đây chỉ có anh thật sự cần em thôi, Sylva."
    hide veyra with dissolve
    "Khi anh đi khỏi, tôi mang cái khay vào góc tối. Tôi nhìn miếng thịt. Rồi tôi trải khăn ra, đặt mọi thứ Veyra đem về lên đó."
    "Tôi là y sư. Khi không biết phải nghĩ gì, tôi khám."
    call puzzle_examine("Khám nghiệm", "Bốn vật Veyra mang về. Xem kỹ từng thứ một.", [
        ("images/items/rope.webp", "Mẩu thừng", "Thừng gai của Orin. Veyra bảo nó đứt vì cọ vào đá.\n\nĐầu đứt phẳng, các sợi dài bằng nhau. Không sợi nào tưa ra."),
        ("images/items/sleeve.webp", "Ống tay áo", "Tay áo bên trái của Orin. Có nhiều lỗ tròn, mép rách nham nhở: kẹp sắt hoặc gai.\n\nVà một đường dài, thẳng, mép gọn. Máu thấm từ phía trong ra."),
        ("images/items/tray.webp", "Khay thịt", "Thịt sẫm màu, thớ mịn. Veyra bảo là thịt muối.\n\nKhông có hạt muối nào. Có một mùi hăng rất nhẹ. Tôi biết mùi này. Tôi không gọi tên nó ra được."),
        ("images/items/kerchief.webp", "Khăn tay của tôi", "Khăn Orin tặng. Tôi vẫn dùng nó để lọc nước.\n\nHoa lưu ly trông hơi giống con sứa. Em ấy tự nói thế.")])
    $ add_clue("rope")
    $ add_clue("sleeve")
    $ add_clue("meat")
    scene bg corner_violet
    show sylva hollow at pc
    with dissolve
    "Sợi thừng không đứt. Vậy thì chuyện gì đã xảy ra với nó?"
label s05_q1:
    menu:
        "Nó mòn dần vì cọ vào đá":
            "Thừng mòn thì các sợi đứt mỗi lúc một cái. Đầu thừng phải xơ ra như chổi. Không phải."
            jump s05_q1
        "Sức nặng của Orin làm nó đứt":
            "Orin nhẹ như con mèo. Sợi thừng này từng kéo cả Bram lẫn cái khiên lên khỏi giếng. Không phải."
            jump s05_q1
        "Có người đã cắt nó":
            "Một nhát. Lưỡi mỏng, rất sắc."
    "Và đường thẳng trên ống tay áo?"
label s05_q2:
    menu:
        "Do kẹp sắt trong ngách":
            "Kẹp sắt để lại những lỗ tròn. Tôi đã thấy chúng rồi. Đường này là thứ khác."
            jump s05_q2
        "Do mũi tên bẫy rỉ sét":
            "Vết tên bắn thì rách toạc và có rỉ. Mép vải này sạch bong."
            jump s05_q2
        "Do một con dao nhỏ":
            "Dao nhỏ. Loại để gọt bút lông."
    "Trong đội này chỉ có một người gọt bút lông."
    play sound "audio/sfx/retch.wav"
    if not persistent.calm_fx:
        with vpunch
    "Tôi nôn. Chẳng có gì để nôn ra cả. Tại khí độc. Mảnh ma thạch yếu rồi, không khí đặc như nước, ai mà chẳng hoa mắt. Y sư mệt mỏi nhìn đâu cũng thấy vết thương."
    if orin_left_note:
        "Tôi lục ngăn ngoài túi thuốc tìm lá bạc hà, và chạm phải một mẩu giấy."
        "{i}\"Em đi mở cửa. Chị đừng giận nữa nhé.\"{/i}"
        "Đi mở cửa. Không phải đi trốn."
        "Tôi chưa từng giận em ấy. Ai đã bảo em ấy là tôi giận?"
    else:
        "Hôm trước Orin hỏi Veyra một câu. Tôi nghe loáng thoáng, và không để tâm. \"Chị Sylva có hết giận không?\""
        "Tôi chưa từng giận em ấy. Ai đã bảo em ấy là tôi giận?"
    "Tôi có thể đứng dậy ngay lúc này. Đánh thức Bram. Nói hết ra."
    "Veyra giữ túi. Veyra giữ đèn. Veyra giữ cổ tay tôi."
    "Tôi gói mẩu thừng lại, nhét xuống đáy túi thuốc. Miếng thịt tôi chôn trong tro."
    show sylva hollow at close with move
    s "Mai mình sẽ nói."
    "Từ trong góc, tiếng nước vẫn nhỏ đều. Tôi bịt tai lại."
    $ knock_caption("• • •   — — —   • • •")
    jump s06

## Cảnh 6 · Ngày 6, sáng · Bram ---------------------------------------------------------------
label s06:
    call chapter("Ngày thứ sáu", "Sáng · Bram", 6, 1, "ash")
    play amb "audio/amb/tomb.wav" fadein 2.0
    play knock "audio/amb/knock.wav" fadein 5.0
    scene bg hall_ash at bg_slow
    show flicker at flick(.5, .7, 1.0, .14)
    show dust
    with slowdis

    "Ta thức dậy vì đói. Ở tuổi ta, người ta thức dậy vì đủ thứ, nhưng đói là thứ thật thà nhất."
    show orin at pr
    show sylva at pl
    with dissolve
    "Bốn đứa. Ta không có con. Vợ ta mất trước khi kịp có. Rồi tự dưng, đến gần sáu mươi, ta có bốn đứa."
    "Thằng cả thì gánh cả thế giới trên vai rồi gãy. Con bé thì lo tới mức quên thở. Thằng út thì đi giày thủng. Còn thằng Veyra..."
    "Nhà nào cũng có một đứa mà mình phải để mắt tới."
    show veyra at pc
    v "Khẩu phần hôm nay."
    "Nó đặt xuống trước mặt mỗi người một mẩu bánh. Bằng hai đốt ngón tay."
    b "Cái gì đây?"
    v "Bữa sáng. Và bữa trưa."
    b "Hôm qua còn bằng bàn tay."
    v "Khí độc ngấm vào túi. Lớp không gian bên trong bị nhiễm mục. Tôi đã phải bỏ đi rất nhiều. Tôi rất tiếc."
    b "Bỏ đi? Bỏ ở đâu? Ta chưa thấy một mẩu bánh mốc nào."
    v "Trong túi, Bram. Nó tan luôn trong đó. Ông muốn tôi giải thích về nếp gấp không gian không?"
    "Nó nói cái giọng ấy. Cái giọng dành cho người mù chữ."
    show orin at pr
    o "Tại cháu cả. Nếu cháu tìm ra cái chốt thì mình đã về nhà rồi. Phần cháu, bác ăn đi ạ."
    b "Ngậm miệng lại mà nhai, thằng ngốc. Ai nhồi vào đầu mày mấy lời đó?"
    "Thằng bé liếc sang Veyra, nhanh như chớp, rồi cúi gằm."
    "Ta không biết chữ cổ. Nhưng ta biết trừ."
    b "Orin. Đưa ta mượn cuốn sổ."
    call puzzle_ration
    scene bg hall_ash
    show flicker at flick(.5, .7, 1.0, .14)
    show bram at pl
    show veyra at pr
    with dissolve
    b "Ba mươi tư."
    v "Gì cơ?"
    b "Trong túi mày phải còn ba mươi tư suất. Còn mấy?"
    "Lần đầu tiên từ khi quen nó, ta thấy nó không trả lời ngay."
    v "...Hai."
    b "Hai."
    b "Vậy là mục mất ba mươi hai suất. Không ba mươi, không bốn mươi. Đúng ba mươi hai. Cái thứ mốc này biết đếm chẵn đấy nhỉ."
    $ add_clue("ration")
    v "Ông đang buộc tội tôi à?"
    b "Tao đang làm toán."
    show sylva at pc
    s "Hai người thôi đi. Kyle đang nghe đấy."
    "Con bé nói mà không nhìn ta. Nó nhìn thằng Veyra trước, như người ta nhìn trời xem có mưa không, rồi mới dám nói."
    "Ta không thích điều đó. Ta không thích chút nào."
    hide sylva with dissolve
    b "Còn chuyện này nữa. Đêm qua ta bò lại đống đá chỗ phòng chôn cất. Ta lôi được cái này ra."
    show item wire at item_show
    $ add_clue("wire")
    pause .8
    hide item with dissolve
    b "Chốt dây đồng. Đá rơi thì dây phải giãn ra, thắt lại rồi mới đứt, đầu dây nhọn như đuôi chuột. Đằng này phẳng lì. Trên bệ còn có vết xước. Mảnh, hai đường, song song."
    b "Đá không biết cắt hai nhát."
    "Không ai nói gì. Tiếng lửa tí tách."
    "Ta nhìn từng đứa. Orin tái mét, nó tưởng ta đang nói nó. Sylva nhìn xuống tay mình."
    "Còn Veyra thì nhìn ta. Không giận. Nó đang tính."
    v "Orin. Cậu có mang dao không?"
    o "Dạ? Cháu... cháu có cái đục nhỏ..."
    b "Tao không hỏi nó!"
    v "Tôi chỉ nghĩ cậu ấy nên được giải thích. Có thể cậu ấy đã cố gỡ chốt, rồi lỡ tay, rồi sợ quá không dám nói. Chuyện đó dễ hiểu mà. Không ai trách cậu ấy cả."
    show orin at pc
    o "Cháu... không... cháu không nhớ là cháu có..."
    v "Cậu không nhớ. Đấy. Bình tĩnh nào."
    "Ta thấy thằng bé tin. Ngay trước mắt ta, ta thấy nó bắt đầu nhớ ra một chuyện chưa từng xảy ra."
    play sound "audio/sfx/clank.wav"
    if not persistent.calm_fx:
        with hpunch
    b "Đủ rồi! Mày nói thêm một câu với nó nữa, tao đập gãy răng mày!"
    hide veyra with dissolve
    "Nó nhún vai, xách đèn đi chỗ khác. Ánh sáng đi theo nó. Đó là vấn đề. Ánh sáng luôn đi theo nó, và rồi tất cả chúng ta cũng phải đi theo."
    hide orin
    scene bg corner_ash at bg_slow
    show kyle blind at sit
    with dissolve
    "Ta tới ngồi với thằng cả. Con bé vừa băng cho nó xong. Băng chặt quá, da phía trên hằn tím cả lên. Ta nới ra một chút. Chắc nó mệt nên quấn vội."
    "Ngón tay Kyle động đậy trên nền đá. Gõ. Cào. Gõ."
    $ knock_caption("• • •   — — —   • • •")
    b "Lạnh à, con trai?"
    "Đấy là tiếng động ta nghe suốt mấy đêm nay. Ta cứ tưởng nước. Tội nghiệp. Tay nó co giật rồi."
    "Hồi xưa ta từng biết cái nhịp này. Hồi còn trong quân. Ba mươi năm trước. Nó cứ lởn vởn ở đầu lưỡi."
    "Ta còn mẩu bánh của mình. Ta chưa ăn."
    menu:
        "Đưa cho Orin":
            $ bram_shared = "orin"
            $ trust += 1
            "Ta nhét nó vào túi áo thằng út lúc nó ngủ gật. Sáng ra nó sẽ tưởng mình để quên. Thằng này dễ lừa lắm."
            "Khi ngẩng lên, ta thấy con bé Sylva đang nhìn. Trông nó không vui. Trông nó như người vừa bị ai tát."
        "Đưa cho Sylva":
            $ bram_shared = "sylva"
            $ trust += 1
            b "Ăn đi. Đừng có cãi. Ta già rồi, ăn vào cũng chỉ tổ tốn."
            "Nó cầm mẩu bánh, và nước mắt nó chảy ra, và nó xin lỗi. Ta hỏi xin lỗi chuyện gì. Nó không nói."
        "Ngâm mềm cho Kyle":
            $ bram_shared = "kyle"
            $ trust += 1
            "Ta nhúng mẩu bánh vào nước, bóp nhuyễn, bón từng chút một. Nó nuốt được hai miếng. Nó nắm lấy tay ta, siết từng nhịp một. Ngắn, ngắn, ngắn."
        "Tự ăn. Phải có ai đó còn đủ sức":
            $ bram_shared = "self"
            $ hunger += 1
            "Ta ăn. Ta nhai thật lâu. Nếu có chuyện, cần có một người đứng vững được. Ta tự nhủ thế, và mẩu bánh nghẹn lại như đá."
    b "Ta sẽ đưa cả bốn đứa về. Nghe chưa? Cả bốn."
    "Kể cả đứa kia. Dù ta có phải tẩn cho nó một trận trước đã."
    "Ta đã nghĩ mình còn nhiều thời gian."
    jump s07
