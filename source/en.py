# English edition of the app, built from the Arabic source. PH: phrases with values inside; TX: whole text segments.
import re
from seg import RX
PH={'engine.js':[
("`${cnt_(f,CMID)} مقابل ${cnt_(of,CMID)}`","`${cnt_(f,CMID)} v ${cnt_(of,CMID)}`"),
("`تفوّق عددي في الوسط أمام ${L(of)}: ${M}`","`More men in midfield than ${L(of)}: ${M}`"),("`نقص عددي في الوسط أمام ${L(of)}: ${M}`","`Fewer men in midfield than ${L(of)}: ${M}`"),
("`تفوّق عددي على الأطراف أمام ${L(of)}`","`More men out wide than ${L(of)}`"),("`أقل عددًا على الأطراف أمام ${L(of)}`","`Fewer men out wide than ${L(of)}`"),
("`جمعتم بها ${b.toFixed(1)} نقطة في المباراة خلال ${u.length} مباريات`","`You averaged ${b.toFixed(1)} points per match with it (matches: ${u.length})`"),
],'jordan.js':[("منتخبات كأس العالم 2026","2026 World Cup national teams"),
(re.compile(r"const AR=\{.*?\};"),"const AR={};"),(re.compile(r"const GB=\{.*?\};"),"const GB={};"),
("let ARN=false;const arName=n=>{if(!ARN)return n;","let ARN=false;const arName=n=>{return n;"),
("new Intl.DisplayNames('ar'","new Intl.DisplayNames('en'"),("c.name}catch{return c.name}};","c.name}catch{return c.name.replace(/-/g,' ')}};"),("localeCompare(b.name,'ar')","localeCompare(b.name,'en')"),
("const ctry=c=>{if(GB[c.name])return GB[c.name];","const ctry=c=>{if(/-/.test(c.code))return c.name.replace(/-/g,' ');"),
("/لا يشمل/","/does not cover/"),
("const nm=t=>document.documentElement.lang=='en'?t.en:t.ar;","const nm=t=>t.en;"),
],'app.js':[("منتخبات كأس العالم 2026","2026 World Cup national teams"),
("سيُحذف فريقك الحالي «${esc(cfg().club)}» وكل ما أدخلته فيه.","This deletes your current team, ${esc(cfg().club)}, and everything you entered for it."),("&&OTHER=='en'?","&&0?"),
("'ar-JO-u-nu-latn'","'en-GB'"),("${+m.ga} - ${+m.gf}</bdi>`","${+m.gf} - ${+m.ga}</bdi>`"),("text-align:right","text-align:left"),
("data-v=\"ar\"","data-v=\"ar\""),(">English</button>",">\\u0627\\u0644\\u0639\\u0631\\u0628\\u064a\\u0629</button>"),("const OTHER='en'","const OTHER='ar'"),
("n==1?'مباراة واحدة':n==2?'مباراتين':n<=10?n+' مباريات':n+' مباراة'","n==1?'1 match':n+' matches'"),
("`مستواه العام ${n1(x)} من 10`","`Overall level: ${n1(x)} out of 10`"),("`${MET[k][0]} ${n1(x)} من 10`","`${MET[k][0]}: ${n1(x)} out of 10`"),
("`${MET[k][0]} ${k=='pp'||k=='sp'?Math.round(x)+'%':x.toFixed(2)+' كل 90 دقيقة'}، ومتوسط خطه ${","`${MET[k][0]}: ${k=='pp'||k=='sp'?Math.round(x)+'%':x.toFixed(2)+' per 90 minutes'}. Average for his line: ${"),
("`أدخل ${esc(at.p.name)} (${POS[at.r]}) مكان ${nm(m.id)}، وارفع خط الضغط.`","`Bring on ${esc(at.p.name)} (${POS[at.r]}) for ${nm(m.id)} and press higher.`"),
("`أدخل ${esc(de.p.name)} (${POS[de.r]}) مكان ${nm(x.id)}، وحوّل إلى 5-4-1 مع انتظار المرتدة.`","`Bring on ${esc(de.p.name)} (${POS[de.r]}) for ${nm(x.id)}, switch to 5-4-1 and wait for the counter.`"),
("`إن كان المطرود مدافعًا، أخرج ${nm(x.id)} وأدخل ${de?esc(de.p.name):'أقرب مدافع'}. والعبوا 4-4-1.`","`If a defender is sent off, take off ${nm(x.id)} and bring on ${de?esc(de.p.name):'your best available defender'}. Play 4-4-1.`"),
("`${esc(at.p.name)} أفضل ورقة هجومية لديك من الدكة. وركّزوا على الكرات الثابتة.`","`${esc(at.p.name)} is your best attacking option from the bench. Focus on set pieces.`"),
("o?'ضد '+esc(o.name)","o?'vs '+esc(o.name)"),
("`أضف ${a.need} من اللاعبين الجاهزين على الأقل.`","`Available players still needed: ${a.need}.`"),
("${esc(z.name)}، ${POS[r]}، ${Math.round","${esc(z.name)}, ${POS[r]}, ${Math.round"),
("`المقترحة ${n1(p.best)}`","`Suggested: ${n1(p.best)}`"),
("الفرق بين ${a.forms[0].f} و${a.forms[1].f} صغير، فاختر ما تدرّب عليه الفريق أكثر.","${a.forms[0].f} and ${a.forms[1].f} are close, so pick the one your team has trained more."),
("لماذا <bdi dir=\"ltr\">${p.f}</bdi>؟","Why <bdi dir=\"ltr\">${p.f}</bdi>?"),
("`${s.app} مشاركة، ${s.raw.g} هدف، ${s.raw.a} حاسمة`","`Apps ${s.app}, goals ${s.raw.g}, assists ${s.raw.a}`"),
("<h2>${W} فوز، ${E} تعادل، ${n-W-E} خسارة</h2>","<h2>Won ${W}, drawn ${E}, lost ${n-W-E}</h2>"),
("ضد ${esc(x.m.vs)}: لعب ${x.k} من 11 لاعبًا في الخطة، والنتيجة ${score(x.m)}","vs ${esc(x.m.vs)}: ${x.k} of the 11 planned players played. Score: ${score(x.m)}"),
("${need(ms).length} من مباريات هذه الفترة بلا تقييم للاعبين. ابدأ بالأحدث التي تتذكرها.","Matches in this period without player ratings: ${need(ms).length}. Start with the latest one you remember."),
("قيّم مباراة ${esc(need(ms)[0].vs)}، ${fd","Rate the ${esc(need(ms)[0].vs)} match, ${fd"),
("يلعب <bdi dir=\"ltr\">${o.f}</bdi> · ${Object.keys(o.ms||{}).length} مباراة مسجلة","Plays <bdi dir=\"ltr\">${o.f}</bdi> · Matches recorded: ${Object.keys(o.ms||{}).length}"),
("'ضد '+d.vs,`${F(","'vs '+d.vs,`${F("),
("${on.length&&0}","${on.length&&0}"),
("`${L.min} د · ${L.rt||'بلا'} تقييم${L.g?` · ${L.g} هدف`:''}`","`${L.min} min · ${L.rt?'rated '+L.rt:'no rating'}${L.g?` · goals ${L.g}`:''}`"),
("'تقييم ضد '+d.vs","'Ratings vs '+d.vs"),("${fd(d.d)}، والنتيجة ${score(d)}. من 1 إلى 10.","${fd(d.d)}. Score: ${score(d)}. Rate from 1 to 10."),("+' د)'","+' min)'"),
("`${z.name}، ${POS[r]}`","`${z.name}, ${POS[r]}`"),
("ثبات الاختيار: بقي في التشكيلة في ${Math.round(sb*100)}% من ${a.N} إعادة حساب بعينات مختلفة من مبارياتكم.","How stable is this pick? He stayed in the line-up in ${Math.round(sb*100)}% of ${a.N} recalculations using different samples of your matches."),
("اعتمدت الخطة على ${nMatch(a.ms.length)} لنا و${nMatch(a.om)} للخصم في الفترة المختارة.","In the selected period, the plan uses ${nMatch(a.ms.length)} of yours and ${nMatch(a.om)} of the opponent."),
("'تمريرات '+nm(b[0])+' الصحيحة أكثر من مجموع تمريراته.'","nm(b[0])+' has more accurate passes than total passes.'"),("'أدخل تقييم '+nm(nr[0])+'.'","'Enter a rating for '+nm(nr[0])+'.'"),
("`خطة ${c.club}${o?' ضد '+o.name:''}`","`${c.club}: match plan${o?' vs '+o.name:''}`"),("`الخطة: ${p.f}`","`Formation: ${p.f}`"),("map(x=>x.name).join('، ')","map(x=>x.name).join(', ')"),
("`جلب تفاصيل المباريات: ${i} من ${n}`","`Getting match details: ${i} of ${n}`"),
("'هدافوه في آخر '+ofull.length+' مباراة: '","'Top scorers in their last '+ofull.length+' matches: '"),("+' ('+x[1]+')').join('، ')","+' ('+x[1]+')').join(', ')"),
("`. استقبل ${lt} من ${gc.length} هدفًا بعد الدقيقة 75`","`. ${lt} of the ${gc.length} goals they conceded came after minute 75`"),("، برخصة CC0 المفتوحة.",", under the open CC0 licence."),("</a> و<a href","</a> and <a href"),
("`وصلت ${nm} مباراة جديدة و${np} لاعبًا جديدًا.${fx.miss.length?' موسم '+fx.miss.join('، ')+' خارج اشتراكك.':''}`","`New matches: ${nm}. New players: ${np}.${fx.miss.length?' Not in your plan: season '+fx.miss.join(', ')+'.':''}`"),
]}
TX=dict(l.split('=',1) for l in '''مدافع حر خلف مهاجميهم=A spare defender behind their strikers
قلبا الدفاع أمام مهاجمين اثنين دون مدافع حر=Two centre backs against two strikers, with no spare man
مدافعون أكثر من اللازم أمام مهاجم واحد=More defenders than needed against one striker
مهاجمان يضغطان على قلبي دفاعهم=Two strikers press their two centre backs
مهاجم واحد أمام ثلاثة مدافعين=One striker against three defenders
تحمي أكثر أمام خصم أقوى في النتائج=Protects more against a side with stronger results
مفتوحة أمام خصم أقوى في النتائج=Open against a side with stronger results
متحفظة أمام خصم أضعف في النتائج=Cautious against a side with weaker results
تهاجم خصمًا أضعف في النتائج=Attacks a side with weaker results
حارس مرمى=Goalkeeper
ظهير أيمن=Right back
قلب دفاع=Centre back
ظهير أيسر=Left back
ارتكاز=Defensive midfielder
وسط=Central midfielder
صانع ألعاب=Attacking midfielder
جناح أيمن=Right winger
جناح أيسر=Left winger
مهاجم=Striker
تقييم الأداء=Match rating
أهداف=Goals
تمريرات حاسمة=Assists
تسديدات على المرمى=Shots on target
تمريرات مفتاحية=Key passes
التحامات ناجحة=Tackles won
اعتراضات=Interceptions
دقة التمرير=Pass accuracy
نسبة التصدي=Save percentage
أهداف مستقبلة=Goals conceded
بطاقات=Cards
جهتهم اليمنى=Their right side
جهتهم اليسرى=Their left side
العمق=Through the centre
الكرات العالية والثابتة=High balls and set pieces
المرتدات والسرعة=Counter-attacks and pace
الضغط=Pressing
آخر=Last
هذا الموسم=This season
الموسم الماضي=Last season
كل البيانات=All data
سرعته أمام خطورة جهتهم اليمنى=His pace against their dangerous right side
سرعته أمام خطورة جهتهم اليسرى=His pace against their dangerous left side
قوته في الكرات العالية التي يعتمدون عليها=His strength in the air against their high balls
سرعته أمام مرتداتهم=His pace against their counter-attacks
سرعته ضد ضعف جهتهم اليسرى=His pace against their weak left side
سرعته ضد ضعف جهتهم اليمنى=His pace against their weak right side
ألعابه الهوائية ضد ضعفهم في الكرات العالية=His heading against a side weak in the air
سرعته خلف دفاع بطيء=His pace behind a slow defence
تغلق الأطراف أمام أخطر مصادرهم=Closes the flanks, their main threat
تترك مساحات على الأطراف حيث خطورتهم=Leaves space on the flanks, where they are dangerous
كثافة في العمق أمام خطورتهم من الوسط=Crowds the centre, where they are dangerous
أقل عددًا في العمق حيث خطورتهم=Fewer players in the centre, where they are dangerous
عدد دفاعي كافٍ ضد مرتداتهم=Enough defenders against their counter-attacks
مكشوفة نسبيًا أمام مرتداتهم=Somewhat exposed to their counter-attacks
تهاجم الأطراف التي يضعفون فيها=Attacks the flanks, where they are weak
لا تستغل ضعف أطرافهم=Does not exploit their weak flanks
زيادة عددية في عمقهم الضعيف=Extra players in their weak centre
لا تستغل ضعف عمقهم=Does not exploit their weak centre
تسمح بضغط عالٍ وهم يخطئون تحت الضغط=Allows a high press, and they make mistakes under pressure
لا تسمح بضغط عالٍ عليهم=Does not allow a high press on them
مناسبة للتحول السريع خلف دفاعهم البطيء=Suits quick breaks behind their slow defence
متحفظة على توجهك الهجومي=Cautious for your attacking approach
تناسب توجهك الهجومي=Suits your attacking approach
تناسب توجهك الدفاعي=Suits your defensive approach
مفتوحة على توجهك الدفاعي=Too open for your defensive approach
إحصائيات كاملة=Full statistics
نتائج وتشكيلات=Results and line-ups
نتائج فقط=Results only
تعذر الاتصال. تحقق من الإنترنت.=Could not connect. Check your internet connection.
رمز الدخول غير صحيح.=Wrong access code.
مفتاح المزود غير مضاف في الخادم.=The provider key or access code is missing on the server.
رد غير مفهوم من المزود. حاول بعد قليل.=The provider sent an unreadable reply. Try again shortly.
اشتراكك لدى المزود لا يشمل هذا الموسم.=Your provider plan does not cover this season.
بلغت حد الطلبات لدى المزود. حاول لاحقًا.=You reached the provider request limit. Try again later.
مفتاح المزود غير صحيح.=The provider key is wrong.
رفض المزود الطلب:=The provider refused the request:
المزود لا يستجيب الآن. حاول بعد قليل.=The provider is not responding. Try again shortly.
اشتراكك لدى المزود لا يشمل الموسم الحالي أو الماضي.=Your provider plan does not cover this season or last season.
سامر حداد=Samer Haddad
نزار عوض=Nizar Awad
رامي سعد=Rami Saad
عمر جابر=Omar Jaber
فارس نجم=Fares Najm
هاني درويش=Hani Darwish
وليد شاهين=Walid Shahin
زيد منصور=Zaid Mansour
طارق يونس=Tareq Younes
باسل كرم=Basel Karam
أنس حمدان=Anas Hamdan
ليث صباح=Laith Sabah
مجد الراوي=Majd Rawi
كريم زهران=Karim Zahran
يزن فؤاد=Yazan Fouad
حسن بدر=Hasan Badr
آدم سليم=Adam Salim
نور خليل=Nour Khalil
مالك ريان=Malek Rayan
جاد عثمان=Jad Othman
الوادي=Valley FC
النجوم=Stars FC
الشراع=Sails FC
المنارة=Lighthouse FC
السهل=Plains FC
الصقور=Falcons FC
الميناء=Harbour FC
القلعة=Castle FC
الجناح الأيمن رقم 7 ينطلق خلف الظهير، والمدافع رقم 4 خطير في الركنيات=Right winger no. 7 runs in behind the full back. Defender no. 4 is dangerous at corners
صانع الألعاب رقم 10 يستلم بين الخطين=Playmaker no. 10 receives between the lines
المهاجم رقم 9 طويل ويستقبل العرضيات=Striker no. 9 is tall and attacks crosses
نادي الشمال=North FC
إنقاص=Decrease
زيادة=Increase
ف=W
خ=L
ت=D
الأنسب المتاح لهذا المركز=Best available for this position
اعتمادًا على تقييمك العام فقط، بلا مباريات مسجلة له=Based only on your overall rating, as he has no recorded matches
يلعب هنا خارج مركزه الأساسي=Playing out of his main position
جهتهم اليمنى خطيرة: الظهير الأيسر يلتزم والجناح الأيسر يعود للمساندة.=Their right side is dangerous: the left back holds and the left winger tracks back.
جهتهم اليسرى خطيرة: الظهير الأيمن يلتزم والجناح الأيمن يعود للمساندة.=Their left side is dangerous: the right back holds and the right winger tracks back.
خطورتهم من العمق: لاعب الارتكاز يبقى أمام قلبي الدفاع ولا يتقدم.=They threaten through the centre: the holding midfielder stays in front of the centre backs.
أقوياء في الكرات العالية: قللوا الأخطاء قرب المنطقة، وراقبوا أطول لاعبيهم رجلًا لرجل في الركنيات.=They are strong in the air: avoid fouls near the box and man-mark their tallest players at corners.
خطيرون في المرتدات: يبقى ثلاثة لاعبين على الأقل خلف الكرة عند كل هجمة.=They are dangerous on the counter: keep at least three players behind the ball in every attack.
يضغطون عاليًا: كرة مباشرة خلف خط ضغطهم بدل البناء القصير.=They press high: play direct balls beyond their press instead of building short.
هاجموا جهتهم اليمنى عبر جناحنا الأيسر مع تقدم الظهير الأيسر.=Attack their right side through our left winger, with the left back pushing up.
هاجموا جهتهم اليسرى عبر جناحنا الأيمن مع تقدم الظهير الأيمن.=Attack their left side through our right winger, with the right back pushing up.
مرروا في العمق بين قلبي دفاعهم مع قادم من الخلف.=Pass between their centre backs to a runner from deep.
أكثروا من العرضيات والركنيات، فهم ضعفاء هوائيًا.=Cross often and win corners, as they are weak in the air.
دفاعهم بطيء في الارتداد: انقلوا الكرة للأمام خلال ثوانٍ من قطعها.=Their defence recovers slowly: move the ball forward within seconds of winning it.
يخطئون تحت الضغط: اضغطوا على أول تمريرة من حارسهم.=They make mistakes under pressure: press the first pass from their goalkeeper.
متأخرون بعد الدقيقة=Behind after minute
لا يوجد مهاجم مناسب على الدكة. قدّم الظهيرين معًا.=No suitable attacker on the bench. Push both full backs up.
متقدمون بعد الدقيقة=Ahead after minute
لا يوجد مدافع مناسب على الدكة. أخّر خط الوسط وأبقِ مهاجمًا واحدًا.=No suitable defender on the bench. Drop the midfield and keep one striker up.
طرد أحد لاعبينا=We have a player sent off
العبوا 4-4-1.=Play 4-4-1.
متعادلون في آخر ربع ساعة=Level in the last 15 minutes
ركّزوا على الكرات الثابتة.=Focus on set pieces.
خطة المباراة=Match plan
خارج الأرض=Away
على أرضنا=Home
تغيير المباراة=Change match
بقيت خطوة قبل أول خطة=One step before your first plan
يجب أن يكون بينهم حارس مرمى.=You also need an available goalkeeper.
يكفي الاسم والمركز وتقييمك العام. الإحصائيات تزيد الدقة لاحقًا.=Name, position and your overall rating are enough. Statistics add accuracy later.
إضافة لاعب=Add player
منخفضة=Low
متوسطة=Medium
عالية=High
اختيارك=Your choice
الخطة المقترحة=Suggested formation
قوة التشكيلة من=Line-up strength out of
الثقة، اضغط للتفاصيل=Confidence, tap for details
اضغط أي لاعب لترى سبب اختياره أو لتبديله.=Tap a player to see why he was picked, or to swap him.
العودة إلى التشكيلة المقترحة=Back to the suggested line-up
مقارنة الخطط=Formations compared
تنبيه:=Watch out:
توجّهك في المباراة=Your approach
دفاعي=Defensive
متوازن=Balanced
هجومي=Attacking
كيف نهاجم=How we attack
لا توجد نقطة ضعف واضحة في بيانات الخصم. أكمل صفحة الخصم لتظهر.=No clear weakness in the opponent data yet. Complete the opponent page to see it.
كيف ندافع=How we defend
لا توجد خطورة واضحة في بيانات الخصم. أكمل صفحة الخصم لتظهر.=No clear threat in the opponent data yet. Complete the opponent page to see it.
انتبه:=Note:
أثناء المباراة=During the match
الدكة=Bench
مشكوك في جاهزيته=Doubtful
المواجهات السابقة=Previous meetings
للاطلاع فقط. المواجهات القليلة لا تغيّر الترتيب وحدها.=For information only. A few meetings do not change the ranking by themselves.
اعتماد الخطة=Confirm plan
نسخ لواتساب=Copy for WhatsApp
الحراسة=Goalkeepers
الدفاع=Defence
الوسط=Midfield
الهجوم=Attack
اللاعبون=Players
بحث بالاسم=Search by name
لا مشاركات في هذه الفترة=No appearances in this period
غير جاهز=Unavailable
لا يوجد لاعبون هنا بعد.=No players here yet.
الرقم من 100، ويقارن اللاعب بزملائه في خطه خلال الفترة المختارة.=Scores are out of 100 and compare each player with teammates in his line over the selected period.
المباريات=Matches
إضافة مباراة=Add match
نقطة في المباراة=Points per match
هدف لنا في المباراة=Goals for per match
هدف علينا في المباراة=Goals against per match
الأحدث أولًا.=Latest first.
نتائجنا حسب الخطة=Our results by formation
متوسط النقاط في المباراة.=Average points per match.
متابعة الخطط المعتمدة=Confirmed plans, checked
تقييم سريع=Quick ratings
كل مباراة=Every match
اللاعبون المسجلون:=Players recorded:
لا مباريات في هذه الفترة=No matches in this period
سجّل النتيجة ومن لعب وتقييمه. تكفي دقيقتان بعد كل مباراة.=Record the score, who played and their ratings. It takes about two minutes after each match.
للموسم الماضي يمكنك إدخال المجموع لكل لاعب من صفحته، بدل تسجيل كل مباراة.=For last season, you can enter season totals on each player page instead of every match.
الخصوم=Opponents
إضافة خصم=Add opponent
المباراة القادمة=Next match
خطورته:=Threat:
خطورته غير محددة بعد=Threat not set yet
ضعفه:=Weakness:
ضعفه غير محدد بعد=Weakness not set yet
أضف خصمك القادم=Add your next opponent
حدد خطته ومصدر خطورته ونقاط ضعفه بلمسات قليلة.=Set their formation, threats and weaknesses in a few taps.
الخطة=Plan
جلب البيانات=Get data
النادي والحفظ=Club and saving
نادٍ تجريبي بأسماء وأرقام غير حقيقية=Sample club with made-up names and numbers
ابدأ بناديك=Start your club
لاعب جديد=New player
الاسم=Name
الرقم=Number
المركز الأساسي=Main position
الجاهزية=Availability
جاهز=Available
مشكوك=Doubtful
لا نسجل نوع الإصابة حفاظًا على خصوصية اللاعب.=We do not record the type of injury, to protect player privacy.
تقييمك العام من=Your overall rating out of
السرعة=Pace
الكرات العالية=Heading
مراكز أخرى يجيدها=Other positions he plays well
مجموع موسم كامل=Season totals
اختياري. استخدمه إن لم تسجل مباريات ذلك الموسم واحدة واحدة. إن سجلتها، تُعتمد المباريات ويُهمل المجموع.=Optional. Use this if you did not record that season match by match. If you did, the matches count and the totals are ignored.
الماضي=Last
الحالي=Current
مباريات=Matches
دقائق=Minutes
متوسط التقييم من=Average rating out of
حفظ وإضافة آخر=Save and add another
تأكيد الحذف=Confirm delete
حذف=Delete
مباراة جديدة=New match
الخصم=Opponent
التاريخ=Date
خطتنا=Our formation
غير معروفة=Unknown
الملعب=Venue
أهدافنا=Our goals
أهدافهم=Their goals
من لعب؟=Who played?
العدد:=Total:
نفس لاعبي آخر مباراة=Same players as the last match
مستوى الإدخال=Level of detail
سريع=Quick
مفصّل=Detailed
المفصّل يضيف التسديد والتمرير والالتحامات، ويزيد الدقة. ما تتركه يُحسب صفرًا.=Detailed adds shots, passes and tackles, and improves accuracy. Anything left empty counts as zero.
السريع يطلب الدقائق والتقييم والأهداف فقط.=Quick asks only for minutes, ratings and basic events.
لم يلعب=Did not play
الدقائق=Minutes
التقييم من=Rating out of
بطاقة صفراء=Yellow card
بطاقة حمراء=Red card
تصديات=Saves
تمريرات صحيحة=Accurate passes
كل التمريرات=Total passes
خصم جديد=New opponent
اسم الفريق=Team name
خطته المعتادة=Usual formation
من أين يهددنا؟=Where are they dangerous?
ضعيف، 5 خطير جدًا.=is weak, 5 is very dangerous.
أين يضعف؟=Where are they weak?
متماسك، 5 ضعيف جدًا.=is solid, 5 is very weak.
بطء الارتداد الدفاعي=Slow defensive recovery
اللعب تحت الضغط=Playing under pressure
أخطر لاعبيه وملاحظاتك=Key players and your notes
مبارياته الأخيرة=Their recent matches
تصحّح تقديرك أعلاه بأرقام فعلية: من أين سجّل ومن أين استقبل.=These correct your estimates with real numbers: where they scored from and where they conceded.
لعب ضد=Played against
كم هدفًا سجّل ومن أين؟=Goals scored, by source
كم هدفًا استقبل ومن أين؟=Goals conceded, by source
إضافة المباراة=Add this match
إلغاء=Cancel
إضافة مباراة للخصم=Add an opponent match
خصم غير مسمى=Unnamed team
راجع المراكز والمستوى=Check positions and level
المزود يعطي خط اللاعب فقط (دفاع، وسط، هجوم). حدد مركزه الدقيق وتقييمك العام، فالخطة تعتمد عليهما.=The provider only gives the line (defence, midfield, attack). Set the exact position and your overall rating, as the plan depends on both.
المستوى العام من=Overall level out of
بيانات ناديك=Your club data
اكتب رمز الدخول الذي حددته عند تركيب التطبيق.=Enter the access code chosen when the app was set up.
رمز الدخول=Access code
عرض الأندية=Show clubs
الدولة=Country
اختر الدولة=Choose a country
الدوري=League
اختر الدوري=Choose a league
يوفر المزود إحصائيات اللاعبين وتقييمهم في هذا الدوري.=The provider has player statistics and ratings for this league.
يوفر المزود النتائج والتشكيلات فقط، فأضف تقييم اللاعبين بنفسك.=The provider has only results and line-ups here, so add player ratings yourself.
يوفر المزود النتائج فقط، فسجّل من لعب وتقييمه بنفسك.=The provider has only results here, so record who played and their ratings yourself.
ناديك=Your club
اختر النادي=Choose a club
المباراة القادمة تلقائيًا=Next match, automatically
سيحل ناديك محل النادي التجريبي.=Your club will replace the sample club.
تبقى تقييماتك ومراكزك وما أدخلته يدويًا كما هي.=Your ratings, positions and manual entries stay as they are.
دوريك غير موجود؟ أغلق هذه الصفحة وأدخل لاعبيك ومبارياتك يدويًا.=League not listed? Close this page and enter your players and matches by hand.
اختر الخصم=Choose an opponent
أضف الخصم أولًا من صفحة الخصوم.=Add the opponent first on the Opponents page.
يُمسح النادي التجريبي وتبدأ بصفحة نظيفة.=The sample club is removed and you start fresh.
اسم النادي أو الفريق=Club or team name
أين تُحفظ بياناتك؟=Where is your data saved?
هذه بيانات تجريبية ولا تُحفظ. اضغط «ابدأ بناديك» لحفظ بياناتك.=This is sample data and is not saved. Tap Start your club to save your own.
في حسابك، وتظهر على أي جهاز تسجّل الدخول منه. لا يراها مستخدم آخر للتطبيق.=In your account, on any device where you sign in. No other user of the app can see it.
على هذا الجهاز فقط حاليًا. إن مسحت بيانات المتصفح فستضيع.=Only on this device for now. Clearing your browser data will delete it.
تنزيل نسخة احتياطية=Download a backup
استعادة نسخة احتياطية=Restore a backup
تأكيد حذف كل بيانات النادي=Confirm: delete all club data
حذف كل البيانات=Delete all data
لماذا اخترناه؟=Why was he picked?
بدائله في هذا المركز=Alternatives for this position
أساسي في مركز آخر، وسيتبادلان=starting elsewhere, they will swap places
لا بديل مناسب متاح.=No suitable alternative available.
سجّل 10 مباريات على الأقل لفريقك، أو اختر فترة أطول.=Record at least 10 matches for your team, or choose a longer period.
سجّل 5 مباريات على الأقل للخصم.=Record at least 5 matches for the opponent.
قيّم اللاعبين بعد المباريات. معظم مبارياتك بلا تقييم.=Rate players after matches. Most of yours have no ratings.
أضف التفاصيل: التسديد والتمرير والالتحامات.=Add details: shots, passes and tackles.
بعض المراكز متقاربة، فالقرار فيها لعينك في التدريب.=Some positions are close calls, so trust what you see in training.
ما مدى دقة النتيجة؟=How accurate is this?
متوسط ثبات اللاعبين الأحد عشر:=Average stability of the eleven picks:
ما يرفع الثقة=What would raise confidence
أي فترة أدق لفريقك؟=Which period is most accurate for your team?
أخفينا كل مباراة سابقة، وتوقعنا تقييم لاعبيها مما قبلها فقط، ثم قارنا بالواقع. الأقل خطأً هنا:=We hid each past match, predicted its player ratings from earlier matches only, then compared. Smallest error:
، لكن الفروق ضئيلة=, but the differences are tiny
متوسط الخطأ بنقاط التقييم من 10. الأقصر أفضل.=Average error in rating points out of 10. Shorter is better.
يظهر هذا الاختبار بعد تسجيل نحو 11 مباراة بتقييمات اللاعبين.=This test appears after about 11 matches with player ratings.
حدود التطبيق=Limits
يقارن لاعبيك ويقترح الأنسب للخصم. لا يتوقع نتيجة المباراة، والقرار الأخير لك.=It compares your players and suggests the best fit for the opponent. It does not predict the result, and the final decision is yours.
إغلاق=Close
حفظ=Save
اكتب اسم اللاعب.=Enter the player name.
الرقم مستخدم للاعب آخر.=Another player has this number.
التقييم من 10.=Ratings go up to 10.
الدقائق أكثر من الممكن لعدد المباريات.=Too many minutes for that number of matches.
أدخل دقائق الموسم ليُحسب المجموع.=Enter the season minutes so the totals can count.
اكتب اسم الخصم.=Enter the opponent name.
اختر تاريخ المباراة.=Choose the match date.
تاريخ المباراة لم يأتِ بعد. سجّلها بعد لعبها.=This date is in the future. Record the match after it is played.
لاعب=a player
مجموع أهداف اللاعبين أكبر من أهداف الفريق.=Player goals add up to more than the team goals.
التمريرات الحاسمة أكثر من أهداف الفريق.=There are more assists than team goals.
مجموع الدقائق أكبر من الممكن لأحد عشر لاعبًا.=Total minutes are more than eleven players can play.
اكتب اسم الفريق.=Enter the team name.
أضف مباراة الخصم المفتوحة أو ألغها أولًا.=Add or cancel the open opponent match first.
هذا الخصم موجود.=This opponent already exists.
قيّم لاعبًا واحدًا على الأقل.=Rate at least one player.
اكتب اسم النادي.=Enter the club name.
التشكيلة:=Line-up:
الدكة:=Bench:
الهجوم:=Attack:
الدفاع:=Defence:
أثناء المباراة:=During the match:
لا دوريات لهذه الدولة لدى المزود.=The provider has no leagues for this country.
لا أندية لهذا الموسم لدى المزود.=The provider has no clubs for this season.
اختر ناديك أولًا.=Choose your club first.
اختر خصمًا غير ناديك.=Choose an opponent other than your club.
هذا التطبيق مرتبط بنادٍ آخر. احذف كل البيانات من «النادي والحفظ» لتغيير النادي.=The app is linked to another club. To change it, delete all data under Club and saving.
جلب مباريات=Getting matches for
جلب قائمة اللاعبين=Getting the squad
جلب مباريات الخصم=Getting opponent matches
لا بيانات لهذا النادي لدى المزود.=The provider has no data for this club.
اكتب رمز الدخول.=Enter the access code.
الاتصال بالمزود=Connecting to the provider
تم الحفظ=Saved
الأقرب إليك=Closest to you
باقي الفرق=Other teams
مباشر=Live
المباراة جارية الآن=Match in progress
ضد=vs
ابدأ المباراة المباشرة=Start live match
أنهِ المباراة الجارية أولًا.=End the match in progress first.
رجوع=Back
فتح فريق جديد؟=Open a new team?
احذفه وافتح=Delete it and open
إبقاء فريقي الحالي=Keep my current team
من الخصم؟=Who is the opponent?
اختر فريقك=Choose your team
فريقك:=Your team:
حسب جدول الدوري المتوفر=From the available league schedule
المنتخبات العربية=Arab teams
باقي المنتخبات=Other teams
اختر فريقك وخصمك، واحصل على أفضل تشكيلة وخطة مع أسبابها.=Choose your team and opponent, and get the best line-up and plan, with reasons.
أكمل مع=Continue with
المباراة القادمة ضد=Next match vs
عدد اللاعبين:=Players:
اختر منتخبًا=Choose a national team
منتخبًا، منها الأردن=national teams, including Jordan
اختر ناديًا=Choose a club
ناديًا=clubs
اختر ناديك=Choose your club
دوريات العالم=Leagues of the world
الدولة ثم الدوري ثم النادي=Country, then league, then club
فريقك الخاص=Your own team
أنشئ فريقك بنفسك=Create your own team
أدخل لاعبيك ومبارياتك، لأي نادٍ أو أكاديمية=Enter your players and matches, for any club or academy
شاهد مثالًا تجريبيًا=See a sample team
نادٍ بأسماء وأرقام غير حقيقية=A club with made-up names and numbers
عن البيانات=About the data
بيانات الفرق الجاهزة مفتوحة وليست مباشرة: قوائم الأندية لهذا الموسم، وتشكيلاتها من الموسم الماضي، والمنتخبات من كأس العالم 2026.=The ready-made teams use open data, not live data: this season’s club squads, last season’s club line-ups, and national teams from the 2026 World Cup.
سياسة الخصوصية=Privacy policy
تفاصيل ومصادر البيانات=Data details and sources
تجهيز الخطة=Preparing the plan
الرئيسية=Home
سيُحذف فريقك الحالي وكل ما أدخلته فيه.=This deletes your current team and everything you entered for it.
تعذر تحميل البيانات. تحقق من الإنترنت.=Could not load the data. Check your internet connection.
منتخبات كأس العالم 2026=World Cup 2026 national teams
منتخبات كأس العالم=World Cup national teams
الدوري الإنجليزي=English Premier League
الدوري الألماني=German Bundesliga
الدوري النمساوي=Austrian Bundesliga
الدوري التركي=Turkish Süper Lig
الدوري الأردني=Jordanian Pro League
الدوري السعودي=Saudi Pro League
الدوري الإماراتي=UAE Pro League
الدوري القطري=Qatar Stars League
الدوري الكويتي=Kuwaiti Premier League
للدوري الإماراتي والقطري والكويتي قوائم هذا الموسم ونتائج الموسمين من ويكيبيديا، بلا تشكيلات. أيام المباريات السابقة غير معروفة، وترتيبها تقريبي. تظهر لك الأندية التي تأكدنا من حداثة قائمتها فقط، والبقية تختارها خصمًا. للدوري الكويتي 19 نتيجة فقط من هذا الموسم.=The UAE, Qatari and Kuwaiti leagues have this season's squads and two seasons of results from Wikipedia, without line-ups. The days of past matches are not known, and their order is approximate. Only clubs whose squad we could confirm as current are offered as your team; the others can be picked as opponents. The Kuwaiti league has only 19 results from this season.
الدوريات العربية=Arab leagues
أندية=clubs
للدوري الأردني والسعودي قوائم هذا الموسم ونتائج الموسمين الماضي والحالي من ويكيبيديا=The Jordanian and Saudi leagues have this season's squads and the results of this season and last, from Wikipedia
، بلا تشكيلات. بعض تواريخ المباريات تقريبية بفارق أيام. مستوى اللاعب مقدّر من مبارياته وأهدافه، ومن لا بيانات عنه يأخذ مستوى متوسطًا.=, without line-ups. Some match dates are approximate, within days. Player levels are estimated from appearances and goals; a player with no data gets an average level.
الدوري الإسباني=Spanish La Liga
الدوري الإيطالي=Italian Serie A
الدوري الفرنسي=French Ligue 1
للدوري الإسباني والإيطالي والفرنسي قوائم هذا الموسم، ونتائج الموسم الماضي ونتائج هذا الموسم حتى 20 أيلول 2026، وجدول المباريات، بلا تشكيلات. مستوى لاعبيها مقدّر من عدد مبارياتهم وأهدافهم.=The Spanish, Italian and French leagues have this season's squads, last season's results, this season's results up to 20 September 2026 and the schedule, without line-ups. Their player levels are estimated from league appearances and goals.
للدوري التركي قوائم هذا الموسم ونتائجه حتى منتصفه (كل مبارياته حتى 20 كانون الأول 2026) من ويكيبيديا، بلا تشكيلات. مستوى لاعبيه مقدّر من عدد مبارياتهم وأهدافهم في الدوري.=The Turkish league has this season's squads and results up to the winter break (all matches to 20 December 2026), from Wikipedia, without line-ups. Its player levels are estimated from league appearances and goals.
أندية جاهزة=Real teams
افتح فريقًا حقيقيًا=Open a real team
فرق حقيقية جاهزة=Real teams, ready to use
البطولة=Competition
فريقك=Your team
اختر الفريق=Choose a team
سيُحذف فريقك الحالي وكل ما أدخلته. اضغط مرة أخرى للتأكيد.=Your current team and everything you entered will be deleted. Tap again to confirm.
تأكيد وفتح الفريق=Confirm and open the team
افتح الفريق=Open the team
عن هذه البيانات=About this data
قوائم لاعبي الأندية لهذا الموسم من ويكيبيديا=Club squads are this season’s, from Wikipedia
، وأغلبها بعد إغلاق انتقالات الصيف. من ترك ناديه لا يظهر في تشكيلاته السابقة.=, most of them from just after the summer transfers. A player who left is not shown in his old club’s line-ups.
التشكيلات والأهداف والتبديلات: الأندية من موسم 2025/26، والمنتخبات من كأس العالم 2026.=Line-ups, goals and substitutions: clubs from season 2025/26, national teams from the 2026 World Cup.
للدوري الإنجليزي والألماني أيضًا جدول هذا الموسم، ونتائجه حتى 20 أيلول 2026.=The English and German leagues also have this season's schedule, with results up to 20 September 2026.
مستوى كل لاعب تقدير أولي من دقائق لعبه ونتيجة الفريق وهو في الملعب. وخطة كل مباراة مقدّرة من مراكز اللاعبين. عدّل ما تراه.=Each player level is a first estimate from his minutes and the score while he was on the pitch. Match formations are estimated from player positions. Change anything you disagree with.
لا تتوفر تقييمات ولا تمريرات حاسمة ولا مصادر الأهداف، فحدد خطورة الخصم وضعفه بنفسك.=There are no ratings, assists or goal sources, so set the opponent's threats and weaknesses yourself.
المصدر:=Source:
اختر الخصم أولًا.=Choose the opponent first.
الفريق جاهز. اضغط أي لاعب لترى سبب اختياره.=Team ready. Tap a player to see why he was picked.
تحميل الفرق=Loading teams
تعذر حفظ اللغة على هذا الجهاز.=Could not save the language on this device.
تمت الإضافة. عدد اللاعبين=Added. Players:
تم الحذف=Deleted
اختر تاريخًا صحيحًا.=Choose a valid date.
اعتُمدت الخطة. سجّل المباراة بعد لعبها لتقارن.=Plan confirmed. Record the match afterwards to compare.
نُسخت الخطة. ألصقها في واتساب.=Plan copied. Paste it into WhatsApp.
انسخ الخطة=Copy the plan
تمت الاستعادة=Restored
الملف ليس نسخة احتياطية صالحة.=This file is not a valid backup.
جلب الدوريات=Getting leagues
جلب الأندية=Getting clubs'''.split('\n'))
def en(name):
    s=open('app/'+name).read()
    for a,b in PH[name]:
        if isinstance(a,str):
            if a=="${on.length&&0}" or a=="data-v=\"ar\"":continue
            assert a in s,(name,a);s=s.replace(a,b)
        else:s,n=a.subn(lambda _:b,s);assert n,(name,a)
    s=re.sub(r"\bt\('[^']*[\u0600-\u06ff][^']*','([^']*)'\)",lambda m:"'"+m[1]+"'",s)
    miss=set()
    def f(m):
        if m[0] in TX:return TX[m[0]]
        miss.add(m[0]);return m[0]
    s=RX.sub(f,s);left=set(re.findall('[\u0600-\u06ff]+',s))
    assert not miss and not left,(name,miss,left);return s
if __name__=='__main__':
    for f in PH:open('app/'+f.replace('.js','.en.js'),'w').write(en(f))
