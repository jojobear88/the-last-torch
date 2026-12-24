## HỒI III — LẬT MẶT NẠ NGƯỜI KỂ CHUYỆN ###############################################

## Cảnh 7 · Ngày 13, rạng sáng · Veyra (vòng lặp) ----------------------------------------
default loop_n = 0
default loop_pick = []

label s07:
    call chapter("Ngày thứ mười ba", "Rạng sáng", 13, 3, "red")
    play music "audio/music/dread.wav" fadein 3.0
    play knock "audio/amb/knock_slow.wav" fadein 3.0
    scene bg hall_dark at bg_slow
    show flicker at flick(.5, .74, .9, .16)
    show vignette pulse
    show screen static_veil(.05)
    with slowdis
    $ knock_caption("•   •   •      —   —   —      •   •   •")

    "Đèn vẫn sáng."
    "Bram không ngủ. Tôi nhận ra điều đó khi đi ngang qua lão lần thứ tư. Người ngủ thì phải thở."
    "Tôi kéo mũ trùm xuống che mặt lão. Để cho lão ấm."
    "Sylva đang giã lá gì đó trong cái cối đá. Đều đều. Cô bảo là pha trà. Tôi khen thơm."
    v "Chúng ta sẽ ổn thôi. Chỉ cần kỷ luật."
    show kyle shade at pc with dissolve
    "Có người đang đứng trước mặt tôi."
    "Người đó đứng được. Trên cả hai chân."
    x "Veyra. Chuyện gì đã xảy ra với chúng tôi?"
    $ loop_n = 0
    $ loop_pick = []

label s07_loop:
    if loop_n == 0:
        menu:
            x "Veyra. Chuyện gì đã xảy ra với chúng tôi?"
            "Xin lỗi":
                $ loop_pick.append("sorry")
                v "Tôi xin lỗi. Tôi rất tiếc vì chuyện đã xảy ra với mọi người."
                "Chuyện đã xảy ra. Như mưa. Như động đất."
            "Im lặng":
                $ loop_pick.append("silent")
                "Tôi không trả lời. Trong đầu, tôi đã trả lời rất hay."
            "Là do Orin sơ suất":
                $ loop_pick.append("blame")
                v "Orin bỏ sót một cái chốt. Thằng bé còn nhỏ. Tôi đã tha thứ cho nó rồi."
        v "Tôi đã làm tất cả những gì có thể. Tôi đã hy sinh vì mọi người."
    elif loop_n == 1:
        show orin shade at pr with dissolve
        menu:
            x "Veyra. Chuyện gì đã xảy ra với chúng tôi?"
            "Xin lỗi, lần này thật lòng hơn":
                v "Tôi xin lỗi! Tôi đã nói là tôi xin lỗi rồi mà, các người còn muốn gì nữa?"
            "Im lặng, và nhìn xuống tay mình":
                "Tay tôi sạch. Tôi đã rửa. Tôi đã dùng phần nước của Kyle để rửa."
            "Là do Bram. Lão tấn công tôi trước":
                v "Lão lao vào tôi! Tôi chỉ tự vệ. Lúc ấy lão đang..."
                "{run}Lúc ấy lão đang bị trói.{/run}{w=.3}{nw}"
                $ glitch(.14)
                v "Lúc ấy lão đang phát điên."
        v "Tôi đã làm tất cả những gì có thể. Tôi đã hy sinh... vì mọi người."
    elif loop_n == 2:
        show bram shade at pl with dissolve
        menu:
            x "{run}Chuyện gì đã xảy ra với chúng tôi?{/run}"
            "Xin lỗi xin lỗi xin lỗi":
                v "Xin lỗi. Xin lỗi. Đấy. Ba lần. Đủ chưa?"
            "Bịt tai lại":
                "Tiếng nước nhỏ giọt to đến mức tôi nghe thấy nó bằng răng."
            "Là do Kyle. Anh ta là đội trưởng":
                v "Đội trưởng phải kiểm tra! Anh thấy vết cạo rồi, anh nhìn thấy nó, và anh vẫn bước vào!"
                "Câu đó đúng. Nó là câu đúng duy nhất tối nay. Tôi ôm nó như ôm một đứa trẻ."
        v "Tôi đã làm tất cả. Những gì có thể. Hy sinh. Mọi người."
    elif loop_n == 3:
        show sylva shade at pcr with dissolve
        menu:
            x "{run}Ai đã cắt sợi dây?{/run}"
            "Tôi không biết":
                "Dao của tôi mỏng. Dao của tôi rất sắc. Tôi dùng nó để gọt bút."
            "Tôi không nhớ":
                "Tôi nhớ. Tôi nhớ cả tiếng nó kêu."
            "Tôi không cố ý":
                "Tôi đã đo trần nhà hai lần. Tôi chỉ đo nhầm độ dài của hành lang."
        v "{run}Tôi đã hy sinh mọi người.{/run}"
        "..."
        v "{run}Vì. Tôi nói là vì mọi người.{/run}"
    else:
        menu:
            x "{run}Ai đã cắt sợi dây?{/run}"
            "Đó không phải lỗi của tôi":
                pass
            "Đó không phải lỗi của tôi ":
                pass
            "Đó không phải lỗi của tôi  ":
                pass
        jump s07_end
    $ loop_n += 1
    window hide
    play sound "audio/sfx/heart.wav"
    $ glitch(.1 + loop_n * .07, .7 + loop_n * .2)
    if not persistent.calm_fx:
        with flash_red
    show screen static_veil(.05 + loop_n * .05)
    jump s07_loop

label s07_end:
    $ glitch(.5, 1.6)
    hide kyle
    hide orin
    hide bram
    hide sylva
    hide screen static_veil
    stop music fadeout .5
    stop knock fadeout .5
    pause 1.0
    show sylva hollow at pr
    with dissolve
    s "Anh nói chuyện với ai thế?"
    v "Không ai cả. Anh... đang cầu nguyện."
    s "Sắp có trà rồi. Mỗi người một ngụm. Uống xong sẽ dễ ngủ."
    v "Em là người duy nhất hiểu anh, Sylva."
    "Cô nhìn tôi. Tôi chưa bao giờ thấy cô nhìn tôi lâu như thế."
    s "Vâng. Em hiểu anh mà."
    s "Vì vậy em cũng có phần trong chuyện này. Đúng không anh?"
    "Tôi mỉm cười. Đúng vậy. Chúng tôi cùng chịu trách nhiệm. Trách nhiệm chia đôi thì mỗi người chỉ còn một nửa. Chia năm thì gần như chẳng còn gì."
    hide sylva with dissolve
    "Trong góc tối, một ngón tay gõ xuống đá."
    play sound "audio/sfx/tap.wav"
    "Tôi biết đó không phải là nước."
    "Tôi vẫn luôn biết."
    jump s08

## Cảnh 8 · Ngày 1, trưa · Kyle (bẻ khóa) — Twist 1 -----------------------------------------
label s08:
    call chapter("Ngày thứ nhất", "Trưa · Kyle", 1, 0, "day")
    play music "audio/music/memory.wav" fadein 2.0 volume .5
    scene bg chamber at bg_slow
    show dust
    with flash_white

    "Trời hôm đó đẹp. Tôi nhớ mình đã nghĩ: trời đẹp thế này mà lại..."
    $ glitch(.18)
    $ ui_stage = 1
    "Không. Bỏ qua đoạn đó đi."
    "Tôi nằm trong bóng tối mười ba ngày rồi. Không có mắt, không có giọng. Tôi chỉ có một ký ức, và tôi mở nó ra xem đi xem lại, cho tới khi nó sờn."
    "Cổ họng tôi bị cháy, nhưng trí nhớ thì không. Có kẻ muốn các người tin rằng tôi không thấy gì cả."
    "Để tôi xếp lại cho đúng."
    call puzzle_memory
    $ seen_day1_truth = True
    $ ui_stage = 2
    stop music fadeout 1.0
    play amb "audio/amb/tomb.wav" fadein 1.0
    scene bg chamber
    show dust
    show veyra at pc
    with dissolve
    "Tiếng \"tách\". Tôi quay lại."
    "Veyra đang quỳ bên vòm cửa, chỗ cậu ấy bảo là để chép cổ ngữ. Tay trái giữ sợi dây đồng. Tay phải cầm con dao gọt bút."
    $ glitch(.2)
    show veyra dark at pc
    show item knife at item_show
    $ add_clue("knife")
    pause 1.0
    hide item with dissolve
    "Sợi dây đứt làm đôi."
    "Cậu ấy ngẩng lên. Chúng tôi nhìn nhau. Chỉ một hơi thở thôi, nhưng đủ dài."
    "Tôi thấy đủ cả: nhựa thông cạo sẵn dưới chân tường. Chỗ đứng sau cùng, ngay ngưỡng cửa, một bước là ra ngoài. Tấm bản đồ chỉ mình cậu ấy đọc được."
    v "Anh không cần phải quay lại đâu, Kyle."
    "Giọng cậu ấy buồn thật sự. Đó là thứ tôi không tài nào hiểu nổi."
    play sound "audio/sfx/collapse.wav"
    if not persistent.calm_fx:
        show layer master at quake
    scene bg chamber_fall
    show dust
    with flash_white
    pause 1.2
    show layer master
    "Orin đứng ngay dưới vòm. Tôi không kịp nghĩ. Tôi đẩy thằng bé ra. Đá rơi xuống chỗ nó vừa đứng, và chân tôi thì vẫn còn ở đó."
    "Rồi cả đại sảnh phía ngoài cũng sập. Cả lối ra. Bản đồ đã ba trăm năm tuổi. Người vẽ nó không ghi rằng mọi thứ trong lăng đều treo trên cùng một sợi dây."
    "Tôi nghe Veyra hét lên. Đó là tiếng hét duy nhất thật lòng của cậu ấy trong cả chuyến đi. Cậu ấy vừa nhận ra mình cũng bị nhốt."
    show veyra dark at pc with dissolve
    "Cậu ấy bò tới chỗ tôi. Cậu ấy nắm tay tôi. Tôi tưởng cậu ấy đổi ý."
    k "Tại... sao?"
    v "Cái Trái Tim này là mồi. Bọn quý tộc thả nó xuống đây từ đời nào, để chôn những kẻ như chúng ta. Tôi đọc được trong văn khố, từ mùa đông."
    v "Nhưng chợ đen đâu cần biết nó là mồi. Một viên thôi, Kyle, đủ cho một người sống cả đời. Không đủ cho năm."
    v "Tôi sẽ kể về anh thật tử tế."
    "Rồi cậu ấy buông tay."
    $ glitch(.2)
    scene black
    show item pouch at item_show
    with dissolve
    "Sau này, tôi nằm nghe Bram làm phép trừ. Ba mươi hai suất. Lão không hiểu tại sao lại là ba mươi hai."
    "Tôi thì hiểu. Tôi đã nằm nhẩm đi nhẩm lại."
    "Đường về bốn ngày. Mỗi ngày hai suất. Cho bốn người."
    "Cậu ấy chỉ xếp lương về cho một người."
    "Trước cả khi chúng tôi rời khỏi Hội, trong cái túi đó, bốn chúng tôi đã chết rồi."
    hide item with dissolve
    scene bg chamber_fall
    show vignette
    show veyra at pcl
    show orin at pcr
    with dissolve
    "Và điều cuối cùng tôi nghe thấy trước khi ngất đi:"
    v "Cậu là đạo tặc. Cậu nói cái hành lang đó sạch bẫy rồi mà?"
    v "Nếu cậu không bỏ sót chốt dây đó, chân Kyle đâu có nát."
    o "Cháu... cháu xin lỗi. Cháu xin lỗi..."
    "Tôi gào lên. Tôi gào bằng tất cả những gì còn lại trong phổi. {i}Không phải nó. Không phải thằng bé.{/i}"
    "Chỉ có máu trào ra."
    scene black with slowdis
    "Vậy nên tôi gõ."
    play sound "audio/sfx/morse_SOS.wav"
    $ knock_caption("• • •   — — —   • • •")
    "Đáng lẽ tôi phải lên tiếng từ sáng hôm đó, lúc nhìn thấy vết cạo. Lúc ấy tôi vẫn còn giọng nói."
    pause .8
    jump s09

## Cảnh 9 · Ngày 11, tối · Sylva — Twist 2 -------------------------------------------------
label s09:
    call chapter("Ngày thứ mười một", "Tối · Sylva", 11, 3, "red")
    play amb "audio/amb/boil.wav" fadein 2.0
    play knock "audio/amb/knock.wav" fadein 6.0
    $ renpy.music.set_volume(.6, 0, channel="knock")
    scene bg hall_red at bg_slow
    show flicker at flick(.5, .7, 1.2, .2)
    show vignette pulse
    with slowdis

    "Tối qua tôi nói: mai mình sẽ nói. Hôm nay là mai."
    show veyra blood at pc
    v "Mọi người căng thẳng quá rồi. Để tôi đọc lại cuộn an thần."
    show item scroll at item_show
    pause .7
    hide item with dissolve
    "Anh đọc. Giọng anh đều và ấm. Những chữ cổ sáng lên lờ mờ như than hồng."
    $ mood = "warm"
    $ ui_stage = 0
    scene bg hall_warm at bg_slow
    show flicker at flick(.5, .68, 1.7, .3)
    show embers
    with Dissolve(2.0)
    play music "audio/music/memory.wav" fadein 2.0 volume .6
    "Và bỗng nhiên bếp lửa cháy đượm. Có mùi hành khô. Nồi súp sôi lục bục, thịt muối, cà rốt, cả một ổ bánh mì vàng ruộm."
    show kyle at pl
    show orin at pr
    with dissolve
    "Kyle ngồi thẳng lưng, cười to. Orin giơ bát lên cho tôi xem: em ăn hết rồi này chị."
    o "Chị Sylva ăn đi. Ngon lắm."
    "Tôi đưa thìa lên miệng."
    o "Chị ơi, nếu em làm xong việc này, chị có hết giận em không?"
    "Tôi dừng lại."
    s "Việc gì hả em?"
    $ glitch(.25)
    o "{run}Em ở ngay đây mà.{/run}"
    stop music fadeout .2
    $ mood = "red"
    $ ui_stage = 3
    scene bg hall_red
    show vignette pulse
    with flash_red
    play sound "audio/sfx/retch.wav"
    "Thìa rơi xuống đất."
    show bram at pl
    with dissolve
    "Bram ngồi đối diện, mắt lờ đờ, nhai chậm rãi, mỉm cười với một người không có ở đó."
    "Tôi nhìn cuộn trục trong tay Veyra. Từ chỗ tôi ngồi, tôi thấy được mặt sau. Lần đầu tiên."
    "Mặt sau cũng có chữ."
    hide bram with dissolve
    "Tôi chờ đến khi Veyra xách đèn đi \"kiểm tra hành lang\". Anh ta để cuộn trục trên túi. Anh ta không nghĩ là tôi dám."
    "Tôi không đọc được cổ ngữ. Nhưng tôi biết vài chữ, như ai cũng biết: chữ trên chuông gió ở cổng lăng. Chữ trên cái đồng hồ cát của Kyle."
    call puzzle_cipher
    scene bg corner_red
    show vignette pulse
    show sylva hollow at pc
    with dissolve
    play sound "audio/sfx/glitch.wav"
    "ẢO GIÁC."
    $ add_clue("scroll")
    "Không phải an thần. Chưa bao giờ là an thần. Mọi bữa ăn ngon. Mọi tiếng cười ngoài hành lang. Đêm Orin đi, Bram ngủ say tới mức gọi không dậy."
    "Vậy thì chúng tôi đã ăn cái gì?"
    "Cái nồi vẫn ở trên bếp. Nước gần cạn. Tôi còn một mình."
    menu:
        "Nhìn vào nồi":
            pass
        "Không nhìn. Mày biết rồi mà":
            "Tôi biết. Tôi biết từ đêm qua. Tôi biết từ lúc ngửi thấy mùi trên cái khay."
            "Nhưng người ta có thể biết một chuyện mà vẫn không nhìn nó. Tôi rất giỏi việc đó."
            "Chân tôi vẫn bước tới."
    stop knock
    scene bg pot with slowdis
    "Mùi hăng nhẹ ấy. Giờ tôi gọi được tên nó rồi."
    "Cồn thảo mộc. Của tôi. Tôi tự ngâm. Tôi đã đổ nó lên một bàn tay, ba ngày trước."
    play sound "audio/sfx/heart.wav"
    "Trên miếng thịt nổi cạnh thành nồi có những mũi chỉ. Năm mũi."
    "Thắt nút hai vòng, rồi quấn ngược lại một vòng."
    pause .8
    "Cả Furedia không ai thắt kiểu ấy."
    if not persistent.calm_fx:
        with flash_red
    stop amb fadeout .5
    scene black with dissolve
    pause 1.2
    "..."
    "{i}\"Nếu cháu làm xong việc này, chị Sylva có hết giận không?\"{/i}"
    pause .6
    scene bg corner_red at bg_slow
    show vignette pulse
    show sylva hollow at close
    with slowdis
    play amb "audio/amb/tomb.wav" fadein 2.0
    "Tôi ngồi xuống sàn. Móng tay tôi cào vào cổ tay, chỗ còn dấu năm ngón của hắn. Cào mãi, như thể lột được lớp da đó đi thì sẽ hết."
    "Đêm qua tôi chôn miếng thịt trong tro. Tôi không ăn. Tôi thấy mình sạch sẽ."
    "Còn đêm kia thì sao?"
    "Đêm kia tôi đói."
    show veyra blood at pl
    show sylva hollow at pr with move
    v "Em nhìn rồi à."
    "Hắn không giật mình. Hắn đặt đèn xuống, ngồi cạnh tôi, thở ra một hơi dài như người đi làm về."
    v "Anh định gánh chuyện này một mình. Anh không muốn em phải biết."
    s "Anh... giết em ấy."
    v "Cái bẫy giết nó. Lúc anh tới thì đã muộn. Lẽ nào để cả ba người còn lại chết theo? Orin sẽ muốn mình có ích. Em biết nó mà. Lúc nào nó cũng muốn có ích."
    s "Em sẽ nói với Bram."
    v "Ừ. Rồi em sẽ nói với lão là em biết từ khi nào?"
    pause .7
    v "Em giấu mẩu thừng dưới đáy túi thuốc. Anh thấy rồi. Em biết từ hôm qua, và em im lặng. Kyle vẫn được bón nước súp này mỗi tối, bởi chính tay em."
    v "Chúng ta giống nhau, Sylva. Chúng ta làm những việc phải làm."
    if sylva_hid_medicine:
        v "À. Và mấy cái rễ trong tay áo em nữa. Kyle biết chưa?"
    menu:
        "Đứng dậy. Đi về phía Bram":
            $ trust += 1
            "Tôi đứng dậy. Tôi bước được bốn bước."
            "Bram đang ngủ, tay vẫn cầm cái bát rỗng, miệng còn hơi mỉm cười. Lão đang mơ thấy một bữa no."
            "Tôi phải nói gì? Cháu xin lỗi, bác vừa ăn thằng út của bác?"
            "Tôi quay lại chỗ cũ, và ngồi xuống."
        "Đi về phía Kyle":
            $ sylva_answered_kyle = True
            $ trust += 1
            "Tôi quỳ xuống bên Kyle. Tôi đặt trán mình lên tay anh."
            s "Anh nói đúng. Từ đầu tới giờ anh nói đúng."
            "Ngón tay anh khựng lại. Rồi gõ tiếp, chậm hơn, lên mu bàn tay tôi. Tôi không biết đọc. Tôi không dám hỏi nghĩa của nó là gì."
        "Ngồi yên":
            $ guilt += 1
            "Tôi ngồi yên. Chân tôi không tê. Tôi muốn ghi lại cho rõ điều đó: chân tôi không tê."
    "Hắn quàng tay qua vai tôi. Tôi để yên."
    "Tôi nghĩ tới nắm lá gói giấy trong túi thuốc. Tôi nghĩ: đủ cho bốn người."
    jump s10

## Cảnh 10 · Ngày 12, chiều · Bram (đối chiếu) -----------------------------------------------
label s10:
    call chapter("Ngày thứ mười hai", "Chiều · Bram", 12, 2, "ash")
    play amb "audio/amb/tomb.wav" fadein 2.0
    scene bg corridor at bg_slow
    show dust
    with slowdis

    "Ta không ăn sáng nay. Tối qua ta mơ một giấc mơ no nê, tỉnh dậy thấy miệng toàn mùi lạ. Đầu ta nhẹ bẫng, nhưng là cái nhẹ của người tỉnh rượu."
    if orin_told_bram:
        "Và ta nhớ ra một câu. Nghe như trong mơ. {i}\"Cháu vào ngách phía tây.\"{/i}"
        "Thằng út đã báo với ta. Nó đã báo với ta, và ta thì ngáy."
    else:
        "Thằng út không chạy trốn. Ta nghĩ về chuyện đó hai ngày trời. Thằng đó xin phép cả khi đi tiểu. Nó không chạy trốn đi đâu hết."
    "Cửa ngách phía tây sập một nửa. Ta kê vai vào mà nâng. Xương ta kêu răng rắc. Lên được một gang."
    play sound "audio/sfx/grind.wav"
    scene bg niche
    show flicker at flick(.52, .8, .8, .15)
    with dissolve
    "Ta to quá, không chui vào được. Ta thò tay vào hết cỡ. Ta chạm phải một chiếc giày. Thủng ở mũi."
    "..."
    "Ta nói chuyện với nó một lúc. Ta sẽ không kể ta đã nói gì."
    "Ta không kéo nó ra được. Kẹp sắt giữ chặt. Và có những chỗ... thứ đã làm vậy với nó không phải là kẹp sắt."
    "Ta chỉ lấy được mặt dây trên cổ. Sáp xanh đã mềm ra vì hơi đèn, dính bê bết vào tay trái ta. Ta không lau."
    show item pendant at item_show
    pause 1.0
    hide item with dissolve
    scene bg hall_ash at bg_slow
    show flicker at flick(.5, .72, .8, .1)
    show sylva hollow at pc
    with fade_long
    "Con bé ngồi một mình. Ta quỳ xuống trước mặt nó, chìa bàn tay ra."
    b "Cháu nhìn đi. Nhìn cho kỹ."
    "Nó nhìn vệt sáp. Nó không hỏi đó là cái gì."
    "Nó không hỏi."
    b "...Cháu biết rồi."
    s "Bác Bram. Bác đi ngủ đi. Cháu xin bác."
    b "Từ khi nào?"
    s "Anh ấy nói... nếu mình im lặng thì sẽ không ai phải chết thêm nữa."
    "Ta chưa bao giờ to tiếng với nó. Chưa một lần."
    if not persistent.calm_fx:
        with hpunch
    b "Cháu mù rồi à, con bé ngốc? Hắn đang dùng cả cháu và thằng Orin làm lá chắn đấy!"
    show sylva hollow at close with move
    "Mặt nó khép lại. Ta thấy rõ. Như người ta khép một cánh cửa. Ta đã chọn sai từ. Cả đời ta luôn chọn sai từ."
    if bram_shared == "orin":
        s "Bác thì chỉ thương mỗi Orin thôi. Hôm ấy bác nhét bánh cho nó. Cháu nhìn thấy. Cháu cũng đói mà, bác."
    elif bram_shared == "sylva":
        s "Bác đừng tốt với cháu nữa. Miếng bánh hôm ấy cháu vẫn chưa ăn. Cháu không dám ăn."
    elif bram_shared == "kyle":
        s "Bác chỉ nghĩ tới anh Kyle. Ai cũng chỉ nghĩ tới anh Kyle. Cả cháu cũng vậy."
    else:
        s "Hôm ấy bác cũng ăn một mình, quay lưng lại với cả nhà. Cháu thấy. Đừng nói với cháu như thể bác khác chúng cháu."
    hide sylva with dissolve
    "Ta đứng dậy. Được. Vậy thì ta tự làm."
    scene bg corner_ash at bg_slow
    show kyle blind at sit
    with dissolve
    play knock "audio/amb/knock_slow.wav" fadein 1.0
    "Nhưng trước hết ta tới chỗ thằng cả. Nó phải biết chuyện thằng út. Nó là đội trưởng."
    b "Kyle. Ta tìm thấy nó rồi."
    "Ngón tay nó dừng lại. Rồi gõ. Khác. Lần này không phải cái nhịp cũ."
    stop knock fadeout .5
    "Và khi không còn thứ súp đó trong bụng, ta bỗng nghe ra."
    "Không phải co giật. Không phải nước nhỏ giọt. Mười hai ngày nay, thằng bé này đang {i}nói chuyện{/i}, và cả lũ chúng ta ngồi cách nó mười bước chân."
    b "Chậm thôi. Chậm thôi, con trai. Bác nghe đây."
    call puzzle_knock
    scene bg corner_ash
    show kyle blind at sit
    with dissolve
    b "V. E. Y. R. A."
    "Kyle thở ra. Hơi thở của người đặt xuống được một tảng đá sau mười hai ngày."
    b "Bác biết. Bác biết rồi, con."
    "Ba mươi hai suất. Bốn ngày. Bốn người. Giờ thì phép trừ nào cũng ra cùng một đáp số."
    show veyra blood at pr with dissolve
    show kyle blind at sit_l with move
    v "Ông đang làm gì với anh ấy vậy, Bram?"
    b "Con dao của mày đâu? Con dao gọt bút."
    v "Sylva. Lại đây em. Nhìn tay lão kìa."
    show sylva hollow at pc with dissolve
    v "Sáp xanh. Dấu niêm của Orin. Thằng bé không bao giờ tháo nó ra. Lão đã gặp nó. Lão gặp nó từ hôm qua, và lão không nói gì với chúng ta."
    v "Lương thực thì vơi. Lão thì vẫn khỏe. Em tự nghĩ xem."
    b "Con bé. Nói với nó đi. Nói cái mà cháu biết."
    "Im lặng. Lửa cũng im."
    "Ta không nhìn thằng Veyra. Ta nhìn con bé. Miệng nó mở ra. Ta thấy lời nói đã lên tới tận môi rồi."
    v "Sylva?"
    s "..."
    s "Cháu... không biết gì cả."
    pause 1.0
    "Nó giỏi hơn nó nghĩ. Suýt nữa thì ta cũng tin."
    v "Tôi không muốn phải làm thế này đâu."
    "Hắn đọc cuộn trục. Đầu gối ta mềm ra. Ta ngửi thấy mùi súp. Ta nghe vợ ta gọi về ăn cơm. Ta biết là giả. Ta vẫn quay đầu lại nhìn."
    scene black with slowdis
    pause .6
    scene bg hall_dark at bg_slow
    show flicker at flick(.5, .74, .9, .14)
    show bram bound at pc
    with slowdis
    "Khi tỉnh lại thì tay ta đã bị trói. Vệt sáp xanh vẫn còn đó. Hắn không buồn lau. Hắn cần nó ở đó."
    show veyra dark at pr
    show bram bound at pl
    with move
    v "Tôi sẽ ghi lại là ông lao vào tôi trước. Như thế tử tế hơn cho ông. Người ta sẽ nói: lão già phát điên vì khí độc."
    b "Mày biết tao tiếc nhất điều gì không?"
    v "Ông nói đi."
    b "Tao từng coi mày là con."
    "Mắt hắn nháy một cái. Chỉ một cái thôi. Rồi hắn lại tính."
    "Ta còn một chút hơi. Ta muốn dùng nó cho đáng."
    menu:
        "Nói với Sylva":
            $ bram_last = "sylva"
            b "Con bé! Nghe ta này. Không muộn đâu. Không bao giờ là muộn đâu, nghe chưa?"
            "Bên kia bếp, có tiếng ai đó nấc lên. Nó nghe thấy. Vậy là được rồi."
        "Nói với Kyle":
            $ bram_last = "kyle"
            b "Kyle! Thằng út không trách con đâu! Nó không trách ai cả!"
            "Từ góc tối, một tiếng gõ. Chỉ một. Ta không cần tra bảng cũng hiểu."
        "Nói với Orin":
            $ bram_last = "orin"
            b "Orin này. Đứng yên đấy đợi ta. Đừng có đi lung tung. Tối lắm."
            "Hắn lùi lại một bước. Hắn nhìn ra sau lưng mình. Ta bật cười. Đó là lần cuối ta cười, và nó rất đáng."
    show veyra dark at close with move
    "Hắn quỳ xuống. Lưỡi dao mỏng lắm. Người ta dùng nó để gọt bút."
    play sound "audio/sfx/cut.wav"
    scene black with flash_red
    stop amb fadeout 1.0
    pause 1.6
    "Ta đếm lại lần cuối. Bốn đứa."
    "Ta đã không đưa được đứa nào về."
    pause 1.2
    jump s11
