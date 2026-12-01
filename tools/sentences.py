# Bob Dictation — sentence bank A1–B2
# (level, topic, english, vietnamese)
S = []
def add(level, topic, rows):
    for en, vi in rows:
        S.append((level, topic, en, vi))

# ---------------- A1 ----------------
add("A1", "Greetings", [
 ("Hello, my name is Linh.", "Xin chào, tên tôi là Linh."),
 ("Nice to meet you.", "Rất vui được gặp bạn."),
 ("How are you today?", "Hôm nay bạn thế nào?"),
 ("I'm fine, thank you.", "Tôi khoẻ, cảm ơn bạn."),
 ("Where are you from?", "Bạn đến từ đâu?"),
 ("I'm from Vietnam.", "Tôi đến từ Việt Nam."),
 ("See you tomorrow.", "Hẹn gặp bạn ngày mai."),
 ("Have a nice day.", "Chúc bạn một ngày tốt lành."),
])
add("A1", "Family", [
 ("I have one brother and two sisters.", "Tôi có một anh trai và hai chị gái."),
 ("My mother is a teacher.", "Mẹ tôi là giáo viên."),
 ("My father works in a hotel.", "Bố tôi làm việc ở một khách sạn."),
 ("This is my best friend.", "Đây là bạn thân nhất của tôi."),
 ("I live with my parents.", "Tôi sống với bố mẹ."),
 ("My sister is twenty years old.", "Chị gái tôi hai mươi tuổi."),
])
add("A1", "Daily life", [
 ("I get up at six o'clock.", "Tôi thức dậy lúc sáu giờ."),
 ("I drink coffee every morning.", "Sáng nào tôi cũng uống cà phê."),
 ("I go to work by motorbike.", "Tôi đi làm bằng xe máy."),
 ("I have lunch at twelve.", "Tôi ăn trưa lúc mười hai giờ."),
 ("I watch TV in the evening.", "Tôi xem TV vào buổi tối."),
 ("I go to bed at eleven.", "Tôi đi ngủ lúc mười một giờ."),
 ("I don't work on Sunday.", "Tôi không làm việc vào Chủ nhật."),
 ("What time is it now?", "Bây giờ là mấy giờ?"),
])
add("A1", "Food & drink", [
 ("I like chicken and rice.", "Tôi thích cơm gà."),
 ("Can I have some water, please?", "Cho tôi xin một ít nước nhé?"),
 ("This soup is very hot.", "Món súp này rất nóng."),
 ("I don't eat meat.", "Tôi không ăn thịt."),
 ("Do you want some tea?", "Bạn có muốn uống trà không?"),
 ("The food is delicious.", "Đồ ăn rất ngon."),
 ("I'm hungry.", "Tôi đói rồi."),
])
add("A1", "Places", [
 ("Where is the bathroom?", "Nhà vệ sinh ở đâu?"),
 ("The bank is next to the market.", "Ngân hàng ở cạnh chợ."),
 ("My house is near the beach.", "Nhà tôi ở gần biển."),
 ("Turn left at the corner.", "Rẽ trái ở góc đường."),
 ("Is there a pharmacy near here?", "Gần đây có hiệu thuốc nào không?"),
 ("Go straight for two minutes.", "Đi thẳng khoảng hai phút."),
])
add("A1", "Shopping", [
 ("How much is this shirt?", "Cái áo này bao nhiêu tiền?"),
 ("It's too expensive.", "Nó đắt quá."),
 ("Do you have a smaller size?", "Bạn có cỡ nhỏ hơn không?"),
 ("I want to buy a new phone.", "Tôi muốn mua một chiếc điện thoại mới."),
 ("Can I pay by card?", "Tôi trả bằng thẻ được không?"),
])
add("A1", "Weather & free time", [
 ("It's very hot today.", "Hôm nay trời rất nóng."),
 ("It's raining outside.", "Bên ngoài trời đang mưa."),
 ("I like playing football.", "Tôi thích chơi bóng đá."),
 ("I listen to music every day.", "Tôi nghe nhạc mỗi ngày."),
 ("Let's go to the cinema.", "Chúng ta đi xem phim đi."),
 ("I can swim.", "Tôi biết bơi."),
 ("My favourite colour is blue.", "Màu yêu thích của tôi là màu xanh dương."),
 ("I'm very tired today.", "Hôm nay tôi rất mệt."),
 ("Can you help me, please?", "Bạn giúp tôi được không?"),
 ("Sorry, I don't understand.", "Xin lỗi, tôi không hiểu."),
])

# ---------------- A2 ----------------
add("A2", "Daily life", [
 ("I usually take a shower before breakfast.", "Tôi thường tắm trước khi ăn sáng."),
 ("I'm going to visit my grandparents this weekend.", "Cuối tuần này tôi sẽ đi thăm ông bà."),
 ("I was very busy yesterday.", "Hôm qua tôi rất bận."),
 ("I forgot my keys at home.", "Tôi để quên chìa khoá ở nhà."),
 ("I've just finished my homework.", "Tôi vừa làm xong bài tập về nhà."),
 ("I need to clean my room tonight.", "Tối nay tôi cần dọn phòng."),
 ("What did you do last night?", "Tối qua bạn đã làm gì?"),
 ("I stayed at home and cooked dinner.", "Tôi ở nhà và nấu bữa tối."),
])
add("A2", "Food & restaurant", [
 ("I'd like to book a table for two.", "Tôi muốn đặt một bàn cho hai người."),
 ("Could I see the menu, please?", "Cho tôi xem thực đơn được không?"),
 ("What do you recommend?", "Bạn gợi ý món gì?"),
 ("Can I have the bill, please?", "Cho tôi xin hoá đơn nhé."),
 ("I'm allergic to seafood.", "Tôi bị dị ứng hải sản."),
 ("Would you like something to drink?", "Bạn có muốn uống gì không?"),
 ("This dish is a little too salty.", "Món này hơi mặn một chút."),
])
add("A2", "Hotel", [
 ("I have a reservation under the name Nam.", "Tôi có đặt phòng dưới tên Nam."),
 ("What time is breakfast served?", "Bữa sáng được phục vụ lúc mấy giờ?"),
 ("Could I have an extra towel, please?", "Cho tôi thêm một chiếc khăn tắm được không?"),
 ("The air conditioner in my room doesn't work.", "Máy lạnh trong phòng tôi không hoạt động."),
 ("Check-out time is at noon.", "Giờ trả phòng là mười hai giờ trưa."),
 ("Is Wi-Fi included in the price?", "Giá đã bao gồm Wi-Fi chưa?"),
])
add("A2", "Travel", [
 ("How long does it take to get to the airport?", "Đi đến sân bay mất bao lâu?"),
 ("I'd like a return ticket to Hanoi.", "Tôi muốn mua một vé khứ hồi đi Hà Nội."),
 ("The train leaves at half past seven.", "Tàu khởi hành lúc bảy giờ rưỡi."),
 ("We went to Hoi An last summer.", "Mùa hè năm ngoái chúng tôi đã đi Hội An."),
 ("Can you take a photo of us?", "Bạn chụp giúp chúng tôi một tấm ảnh được không?"),
 ("Excuse me, is this seat free?", "Xin lỗi, chỗ này có ai ngồi chưa?"),
])
add("A2", "Work & study", [
 ("I'm learning English because I need it for my job.", "Tôi học tiếng Anh vì tôi cần nó cho công việc."),
 ("My English is getting better.", "Tiếng Anh của tôi đang tốt lên."),
 ("Could you speak more slowly, please?", "Bạn nói chậm hơn được không?"),
 ("How do you spell your name?", "Tên bạn đánh vần thế nào?"),
 ("I start work at eight thirty.", "Tôi bắt đầu làm việc lúc tám giờ rưỡi."),
 ("My boss is very friendly.", "Sếp của tôi rất thân thiện."),
 ("I have a meeting this afternoon.", "Chiều nay tôi có một cuộc họp."),
])
add("A2", "Health & feelings", [
 ("I have a headache.", "Tôi bị đau đầu."),
 ("You should drink more water.", "Bạn nên uống nhiều nước hơn."),
 ("I didn't sleep well last night.", "Tối qua tôi ngủ không ngon."),
 ("I'm a bit nervous about the test.", "Tôi hơi lo lắng về bài kiểm tra."),
 ("I'm so happy to see you again.", "Tôi rất vui được gặp lại bạn."),
 ("Don't worry, everything will be fine.", "Đừng lo, mọi chuyện sẽ ổn thôi."),
])
add("A2", "Free time & plans", [
 ("Are you free on Saturday evening?", "Tối thứ Bảy bạn có rảnh không?"),
 ("Let's meet at the coffee shop at three.", "Chúng ta gặp nhau ở quán cà phê lúc ba giờ nhé."),
 ("I've never been to Japan.", "Tôi chưa bao giờ đến Nhật Bản."),
 ("I play badminton twice a week.", "Tôi chơi cầu lông hai lần một tuần."),
 ("It's colder than yesterday.", "Hôm nay lạnh hơn hôm qua."),
 ("What kind of music do you like?", "Bạn thích thể loại nhạc nào?"),
 ("I'm thinking about buying a new laptop.", "Tôi đang tính mua một chiếc laptop mới."),
 ("It might rain this afternoon.", "Chiều nay có thể trời sẽ mưa."),
 ("Could you call me back later?", "Bạn gọi lại cho tôi sau được không?"),
 ("I'm sorry I'm late.", "Xin lỗi tôi đến muộn."),
])

# ---------------- B1 ----------------
add("B1", "Daily conversation", [
 ("I've been living here for about five years.", "Tôi đã sống ở đây khoảng năm năm rồi."),
 ("If I have time, I'll call you tonight.", "Nếu có thời gian, tối nay tôi sẽ gọi cho bạn."),
 ("I used to play the guitar when I was a student.", "Hồi còn là sinh viên, tôi từng chơi guitar."),
 ("I'm not sure what you mean.", "Tôi không chắc ý bạn là gì."),
 ("Do you mind if I open the window?", "Bạn có phiền không nếu tôi mở cửa sổ?"),
 ("It depends on how much time I have.", "Còn tuỳ vào việc tôi có bao nhiêu thời gian."),
 ("I was about to call you.", "Tôi vừa định gọi cho bạn."),
 ("I'm looking forward to seeing you next week.", "Tôi rất mong được gặp bạn vào tuần sau."),
 ("I ran into an old friend at the supermarket.", "Tôi tình cờ gặp một người bạn cũ ở siêu thị."),
 ("Could you remind me to buy some milk?", "Bạn nhắc tôi mua sữa được không?"),
])
add("B1", "Work", [
 ("I'm in charge of training new staff.", "Tôi phụ trách đào tạo nhân viên mới."),
 ("We need to finish this report by Friday.", "Chúng ta cần hoàn thành báo cáo này trước thứ Sáu."),
 ("I'm afraid I can't make it to the meeting.", "Tôi e là tôi không thể đến dự cuộc họp được."),
 ("Let me check my schedule and get back to you.", "Để tôi xem lịch rồi báo lại cho bạn."),
 ("She was promoted to manager last month.", "Cô ấy được thăng chức làm quản lý vào tháng trước."),
 ("I've applied for a job at a five-star hotel.", "Tôi đã nộp đơn xin việc ở một khách sạn năm sao."),
 ("Working night shifts is really tiring.", "Làm ca đêm thực sự rất mệt."),
 ("Could you send me the details by email?", "Bạn gửi cho tôi thông tin chi tiết qua email được không?"),
])
add("B1", "Hotel & restaurant", [
 ("I'm sorry for the wait. Your table is ready now.", "Xin lỗi vì đã để quý khách chờ. Bàn của quý khách đã sẵn sàng."),
 ("Would you prefer a room with a sea view?", "Quý khách có muốn phòng nhìn ra biển không?"),
 ("I'll send someone to fix it right away.", "Tôi sẽ cho người lên sửa ngay."),
 ("Your room will be ready in about twenty minutes.", "Phòng của quý khách sẽ sẵn sàng trong khoảng hai mươi phút nữa."),
 ("Is there anything else I can help you with?", "Tôi có thể giúp gì thêm cho quý khách không?"),
 ("The steak comes with fries or a salad.", "Món bít tết được ăn kèm khoai tây chiên hoặc salad."),
 ("We can keep your luggage until you leave.", "Chúng tôi có thể giữ hành lý cho quý khách đến khi quý khách đi."),
 ("I'll let the chef know about your allergy.", "Tôi sẽ báo cho đầu bếp về việc quý khách bị dị ứng."),
])
add("B1", "Opinions & feelings", [
 ("In my opinion, learning English online is more convenient.", "Theo tôi, học tiếng Anh trực tuyến tiện hơn."),
 ("I totally agree with you.", "Tôi hoàn toàn đồng ý với bạn."),
 ("I see your point, but I don't think it's a good idea.", "Tôi hiểu ý bạn, nhưng tôi không nghĩ đó là ý hay."),
 ("I was really disappointed with the service.", "Tôi thực sự thất vọng với dịch vụ."),
 ("I'm getting used to waking up early.", "Tôi đang dần quen với việc dậy sớm."),
 ("It's not as difficult as I thought.", "Nó không khó như tôi nghĩ."),
 ("I can't stand waiting in long queues.", "Tôi không chịu nổi việc xếp hàng dài."),
 ("It was the best trip I've ever had.", "Đó là chuyến đi tuyệt nhất mà tôi từng có."),
])
add("B1", "Health & lifestyle", [
 ("I've decided to go to the gym three times a week.", "Tôi đã quyết định đi tập gym ba lần một tuần."),
 ("You'd better see a doctor if it doesn't get better.", "Nếu không đỡ thì bạn nên đi khám bác sĩ."),
 ("I've been trying to eat less sugar.", "Dạo này tôi đang cố ăn ít đường hơn."),
 ("I hurt my back while I was playing pickleball.", "Tôi bị đau lưng khi đang chơi pickleball."),
 ("Getting enough sleep is really important.", "Ngủ đủ giấc thực sự rất quan trọng."),
 ("I feel much better than yesterday.", "Tôi thấy khoẻ hơn hôm qua nhiều."),
])
add("B1", "Travel & plans", [
 ("Our flight was delayed because of the storm.", "Chuyến bay của chúng tôi bị hoãn vì bão."),
 ("We're planning to travel around Vietnam next year.", "Chúng tôi đang lên kế hoạch du lịch vòng quanh Việt Nam vào năm sau."),
 ("If it rains, we'll stay in the hotel.", "Nếu trời mưa, chúng tôi sẽ ở lại khách sạn."),
 ("I've already packed my suitcase.", "Tôi đã xếp vali xong rồi."),
 ("We got lost on the way to the museum.", "Chúng tôi bị lạc trên đường đến bảo tàng."),
 ("You should try the local food when you're there.", "Khi ở đó bạn nên thử đồ ăn địa phương."),
 ("Have you ever thought about living abroad?", "Bạn đã bao giờ nghĩ đến việc sống ở nước ngoài chưa?"),
 ("It took us three hours to get there.", "Chúng tôi mất ba tiếng để đến đó."),
 ("The tickets were sold out, so we went somewhere else.", "Vé đã bán hết nên chúng tôi đi chỗ khác."),
 ("I'd rather stay at home than go out tonight.", "Tối nay tôi thà ở nhà còn hơn đi ra ngoài."),
])

# ---------------- B2 ----------------
add("B2", "Conversation", [
 ("I wish I had more time to spend with my family.", "Ước gì tôi có nhiều thời gian hơn để ở bên gia đình."),
 ("If I had known about the traffic, I would have left earlier.", "Nếu tôi biết trước là kẹt xe thì tôi đã đi sớm hơn rồi."),
 ("It's no use complaining about things you can't change.", "Phàn nàn về những điều mình không thể thay đổi thì chẳng ích gì."),
 ("I didn't mean to hurt your feelings.", "Tôi không cố ý làm bạn tổn thương."),
 ("I'll let you know as soon as I hear anything.", "Tôi sẽ báo cho bạn ngay khi tôi nghe được tin gì."),
 ("You must have been really tired after such a long trip.", "Chắc hẳn bạn đã rất mệt sau một chuyến đi dài như vậy."),
 ("I'm not used to speaking in front of so many people.", "Tôi không quen nói trước đông người như vậy."),
 ("Whatever happens, I'll always support you.", "Dù có chuyện gì xảy ra, tôi sẽ luôn ủng hộ bạn."),
 ("She keeps putting off going to the dentist.", "Cô ấy cứ trì hoãn việc đi nha sĩ mãi."),
 ("We should have booked the tickets earlier.", "Lẽ ra chúng ta nên đặt vé sớm hơn."),
])
add("B2", "Work & career", [
 ("I'm considering changing careers, but it's a big risk.", "Tôi đang cân nhắc chuyển nghề, nhưng đó là một rủi ro lớn."),
 ("The project was completed ahead of schedule.", "Dự án đã được hoàn thành sớm hơn kế hoạch."),
 ("We need to come up with a better solution.", "Chúng ta cần nghĩ ra một giải pháp tốt hơn."),
 ("He's been working here longer than anyone else.", "Anh ấy làm việc ở đây lâu hơn bất kỳ ai khác."),
 ("I'd appreciate it if you could reply as soon as possible.", "Tôi sẽ rất cảm kích nếu bạn có thể trả lời sớm nhất có thể."),
 ("The meeting has been postponed until next Monday.", "Cuộc họp đã được hoãn đến thứ Hai tuần sau."),
 ("Customer satisfaction is our top priority.", "Sự hài lòng của khách hàng là ưu tiên hàng đầu của chúng tôi."),
 ("I'm responsible for handling customer complaints.", "Tôi chịu trách nhiệm xử lý các khiếu nại của khách hàng."),
])
add("B2", "Hotel & restaurant", [
 ("I do apologise for the inconvenience. Let me see what I can do.", "Tôi thành thật xin lỗi vì sự bất tiện này. Để tôi xem tôi có thể làm gì."),
 ("As a gesture of goodwill, we'd like to offer you a free upgrade.", "Để thể hiện thiện chí, chúng tôi xin được nâng hạng phòng miễn phí cho quý khách."),
 ("Unfortunately, we're fully booked for that date.", "Rất tiếc, chúng tôi đã kín phòng vào ngày đó."),
 ("Would you like me to arrange an airport transfer for you?", "Quý khách có muốn tôi sắp xếp xe đưa đón sân bay không?"),
 ("All our dishes are made with fresh local ingredients.", "Tất cả các món ăn của chúng tôi đều được làm từ nguyên liệu tươi của địa phương."),
 ("I'm afraid the kitchen closes at ten.", "Tôi e là bếp đóng cửa lúc mười giờ."),
 ("Please don't hesitate to contact reception if you need anything.", "Nếu cần gì, quý khách cứ liên hệ lễ tân nhé."),
 ("Your feedback helps us improve our service.", "Ý kiến của quý khách giúp chúng tôi cải thiện dịch vụ."),
])
add("B2", "Opinions & society", [
 ("Social media has changed the way we communicate.", "Mạng xã hội đã thay đổi cách chúng ta giao tiếp."),
 ("There are both advantages and disadvantages to working from home.", "Làm việc tại nhà có cả ưu điểm lẫn nhược điểm."),
 ("I'm not convinced that it's the right decision.", "Tôi không tin chắc đó là quyết định đúng."),
 ("It's worth spending money on a good education.", "Đáng để bỏ tiền cho một nền giáo dục tốt."),
 ("Generally speaking, people in big cities are busier.", "Nói chung, người ở thành phố lớn bận rộn hơn."),
 ("Tourism plays an important role in the local economy.", "Du lịch đóng vai trò quan trọng trong nền kinh tế địa phương."),
 ("The more you practise, the more confident you'll become.", "Bạn càng luyện tập nhiều thì bạn càng tự tin hơn."),
 ("It's hard to say which option is better.", "Thật khó để nói lựa chọn nào tốt hơn."),
])
add("B2", "Life & feelings", [
 ("I've finally got used to living on my own.", "Cuối cùng tôi cũng đã quen với việc sống một mình."),
 ("It took me a while to get over the disappointment.", "Tôi mất một thời gian mới vượt qua được sự thất vọng."),
 ("I can't help feeling nervous before an interview.", "Tôi không thể không cảm thấy lo lắng trước buổi phỏng vấn."),
 ("Looking back, I realise I made the right choice.", "Nhìn lại, tôi nhận ra mình đã lựa chọn đúng."),
 ("No matter how busy I am, I always make time for exercise.", "Dù bận đến đâu, tôi luôn dành thời gian để tập thể dục."),
 ("I'd been waiting for an hour before the bus finally arrived.", "Tôi đã đợi một tiếng đồng hồ thì xe buýt mới đến."),
 ("Not only is she smart, but she's also very kind.", "Cô ấy không chỉ thông minh mà còn rất tốt bụng."),
 ("I'm thinking of taking a few days off to recharge.", "Tôi đang tính nghỉ vài ngày để nạp lại năng lượng."),
 ("By the time we arrived, the show had already started.", "Khi chúng tôi đến thì buổi diễn đã bắt đầu rồi."),
 ("Had I known it was your birthday, I would have bought you a gift.", "Nếu biết hôm đó là sinh nhật bạn thì tôi đã mua quà cho bạn rồi."),
 ("She's the kind of person who never gives up.", "Cô ấy là kiểu người không bao giờ bỏ cuộc."),
 ("It turned out to be much easier than we expected.", "Hoá ra nó dễ hơn nhiều so với chúng tôi nghĩ."),
 ("I'll have finished the course by the end of the year.", "Đến cuối năm tôi sẽ hoàn thành khoá học."),
 ("You can't judge a book by its cover.", "Đừng trông mặt mà bắt hình dong."),
 ("Let's make the most of the time we have.", "Hãy tận dụng tối đa thời gian chúng ta có."),
 ("There's no point in worrying about it now.", "Bây giờ có lo lắng về chuyện đó cũng chẳng ích gì."),
])

if __name__ == "__main__":
    from collections import Counter
    print(len(S), Counter(s[0] for s in S))
