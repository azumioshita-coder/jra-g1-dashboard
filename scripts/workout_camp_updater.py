import re
import urllib.request

# 2026年 チャンピオンズカップ (G1) 全16頭 精査済み一週前・最終追い切り＆陣営コメントデータベース
CURATED_WORKOUT_CAMP_DB = {
    "20": {
        "ミッキーファイト": {
            "trainingGrade": "S",
            "trainingCourse": "美浦W",
            "trainingTime": "81.0 - 64.9 - 50.8 - 37.0 - 11.6 (馬なり)",
            "trainingComment": "【調教S・木曜迫力併入】1週前に6F82.5-11.8の好時計で意欲的に負荷をかけ、最終木曜追いは美浦Wで僚馬の後ろからリズム良く折り合って内から馬なり11.6秒で併入。1週間でフォームが劇的に良化し最高潮の仕上がり。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦W (良)",
                "jockey": "助手",
                "time": "82.5 - 66.5 - 51.3 - 36.6 - 11.8",
                "state": "馬なり・併せ先着",
                "grade": "A+",
                "comment": "美浦Wで長めから意欲的に追われ6F82.5-36.6-11.8の好時計。まだ良化途上ながらバランス抜群のフットワークで併せ馬に余裕の先着。"
            },
            "workoutFinal": {
                "date": "12/03(木)",
                "course": "美浦W (良)",
                "jockey": "助手",
                "time": "81.0 - 64.9 - 50.8 - 37.0 - 11.6",
                "state": "馬なり・併入",
                "grade": "S",
                "comment": "2馬身先行する僚馬の後ろでじっくり折り合い、直線内から馬なりのまま11.6秒の鋭伸で併入。1週前よりフォーム・気配ともに大幅良化。"
            },
            "strengths": "【調教S・木曜追いで仕上がり最高潮】1週前CW6F82.5→木曜最終W6F81.0-11.6を馬なりでマーク。帝王賞・日本テレビ盃連勝の勢いそのままに田中博康調教師が「春から計画的に狙ってきた舞台」と公言する必勝態勢。",
            "concerns": "1番人気候補として他馬から徹底マークを受ける立場。6枠11番から中京ダート1800mの3〜4コーナーにかけて外を回されるロスを地力でねじ伏せ切れるかが課題。",
            "campComment": {
                "rating": "S",
                "confidenceLabel": "必勝態勢・春からの目標",
                "trainer": "田中博康 調教師",
                "trainerComment": "「馬の後ろでリズムよく追走して、自発的に伸びたところで終わればいいと思って見ていましたが、その通りの内容。この1週間でフォームの変化もあるし、仕上がり具合が随分と進んだ印象です。中央のGⅠタイトルを取らせなければいけないと春から計画的に挑む舞台なので、何とかと思っています」",
                "jockey": "戸崎圭太 騎手",
                "jockeyComment": "「前走までで交流重賞を連勝し充実期。左回り1800mのコーナーワークもスムーズに捌ける自信があり、大舞台でも能力を出し切るだけ」"
            }
        },
        "ロードクロンヌ": {
            "trainingGrade": "S",
            "trainingCourse": "栗東CW",
            "trainingTime": "83.1 - 66.9 - 52.2 - 37.2 - 11.4 (馬なり)",
            "trainingComment": "【調教S・最終11.4秒の絶品キレ味】1週前に横山和生騎手が騎乗しブリンカー着用で集中力を高め、最終CW単走は馬なりでラスト1F11.4秒の抜群の伸び。今週の追い切り最上位クラス。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "横山和生",
                "time": "82.1 - 66.3 - 51.4 - 36.7 - 11.7",
                "state": "強め・ブリンカー着用",
                "grade": "A+",
                "comment": "久々に横山和生騎手が跨がりブリンカー効果を確認しながらしっかりと負荷。みやこS制覇後の反動なく力強い脚取り。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東CW (良)",
                "jockey": "助手",
                "time": "83.1 - 66.9 - 52.2 - 37.2 - 11.4",
                "state": "馬なり・単走",
                "grade": "S",
                "comment": "伸び伸びとしたフォームから直線1Fだけ指示通りにシャープに反応しラスト11.4秒をマーク。好調維持どころかさらなる上積みを感じさせる絶好の動き。"
            },
            "strengths": "【調教S・栗東CW11.4秒の絶品仕上げ】1週前のブリンカー効果チェックから最終追いは余力十分で11.4秒を計時。中3週でも疲れゼロの張りを維持し、四位調教師も左回り1800mに自信。",
            "concerns": "重賞勝ちはあるもののG1最高峰相手ではあとワンパンチ足りない局面もあり、5枠10番から好位で脚を溜められるかが鍵。",
            "campComment": {
                "rating": "S",
                "confidenceLabel": "絶好調維持・G1獲りへ気合",
                "trainer": "四位洋文 調教師",
                "trainerComment": "「1週前は横山和騎手が久々に手綱を取って、ずぶとい面への刺激としてブリンカーを着用してチェックしてもらった。今週は上がり1ハロンだけシャープに動かす指示でいい動きだったね。すこぶる元気で左回りや1800mの距離も全然問題ない」",
                "jockey": "横山和生 騎手",
                "jockeyComment": "「1週前で状態とギアの入り方をしっかり確認できた。GⅠでも遜色ないデキにあり、自分のリズムで立ち回れば勝負になる」"
            }
        },
        "ダブルハートボンド": {
            "trainingGrade": "A+",
            "trainingCourse": "栗東坂路",
            "trainingTime": "54.7 - 39.7 - 25.9 - 13.0 (馬なり)",
            "trainingComment": "【調教A+・坂井騎手3週連続騎乗】1週前坂路で53.4-13.2の強め併せ馬で3馬身先着のS級負荷を課し、最終は重い馬場を考慮し馬なり54.7-13.0で余力十分。昨年連覇時を上回る気配。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東坂路 (稍重)",
                "jockey": "坂井瑠星",
                "time": "53.4 - 38.6 - 25.2 - 13.2",
                "state": "強め・併せ3馬身先着",
                "grade": "S",
                "comment": "主戦・坂井瑠星騎手が騎乗し併せ馬でビッシリ追われ3馬身先着。馬をピリッとさせるスイッチを入れる濃密な内容。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "坂井瑠星",
                "time": "54.7 - 39.7 - 25.9 - 13.0",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "時計のかかる馬場でも体幹ブレずにラスト13.0秒。最後も追わずに余力を残しており、昨年覇者の叩き2戦目として文句なしの良化。"
            },
            "strengths": "【調教A+・牝馬初連覇＆坂井4連覇へ万全】1週前に坂井騎手騎乗でビッシリ負荷をかけて3馬身先着、最終も余力残しで好気配。指揮官が「前走より今回の方がいい」と明言する叩き2戦目。",
            "concerns": "史上初の牝馬連覇を目指す中、7枠13番の外寄りの枠から牡馬一線級と斤量56kgでタフな流れをこなせるか。",
            "campComment": {
                "rating": "A+",
                "confidenceLabel": "叩き2戦目で大幅良化",
                "trainer": "大久保龍志 調教師",
                "trainerComment": "「坂井騎手が『ズブくなってきたかも』とのことだったので、馬をピリッとさせる意味で3週連続乗ってもらいました。きょうはリズム良く最後はジッとしていたので馬の状態はいい。前走は休み明けの感じがありましたし、今回の方がいいかなと思っています」",
                "jockey": "坂井瑠星 騎手",
                "jockeyComment": "「先週、先々週と乗せていただき、それを踏まえてある程度しっかりやるイメージでいました。馬場が重たいので時計は出なかったが内容自体は良かった。せっかくチャレンジできるので連覇と記録を一緒に作りたい」"
            }
        },
        "シルバーレシオ": {
            "trainingGrade": "A+",
            "trainingCourse": "栗東坂路",
            "trainingTime": "53.5 - 39.0 - 25.2 - 12.8 (強め)",
            "trainingComment": "【調教A+・Cデムーロ騎手連続騎乗で抜群の気配】1週前にCWで82.7-11.5の好ラップ、最終もC.デムーロ騎手を背に坂路53.5-12.8で併せ先着。「先週よりはるかに上がった」と野中師も手応え。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "C.デムーロ",
                "time": "82.7 - 67.1 - 52.0 - 36.9 - 11.5",
                "state": "強め・併せ先着",
                "grade": "A+",
                "comment": "C.デムーロ騎手とコンタクトを取りながらCWでラスト11.5秒の鋭い伸び。手応え十分にパートナーを先着し能力の片鱗を披露。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "C.デムーロ",
                "time": "53.5 - 39.0 - 25.2 - 12.8",
                "state": "強め・併せ先着",
                "grade": "A+",
                "comment": "手応え優勢のまま併走相手を圧倒し、追えばまだまだ伸びそうな抜群の雰囲気。3歳世代JDC王者の上昇度が一目瞭然。"
            },
            "strengths": "【調教A+・3歳馬7年ぶり快挙へ急上昇】1週前CW82.7-11.5→最終坂路53.5-12.8で連続併せ先着。C.デムーロ騎手との息も合っており、野中調教師も「先週よりはるかに良化」と評価。",
            "concerns": "まだ心身に若さが残る3歳世代で古馬ダートG1の最高峰メンバーと真っ向勝負。5番枠で砂を被った際の反応が鍵。",
            "campComment": {
                "rating": "A+",
                "confidenceLabel": "急成長中・大物感あり",
                "trainer": "野中賢二 調教師",
                "trainerComment": "「まだ心身ともに若い“未完の大器”だが持っている心臓は凄い。今朝はすごくキビキビ動いていたし、先週よりはるかに上がっているなという感触です。かなりの顔ぶれの馬たちに肩を並べられるチャンスはある」",
                "jockey": "C.デムーロ 騎手",
                "jockeyComment": "「非常に乗りやすい馬で手応え十分に動けている。先週・今週とコンタクトを取れており、3歳馬でも通用するポテンシャルを感じる」"
            }
        },
        "ムルソー": {
            "trainingGrade": "S",
            "trainingCourse": "栗東坂路",
            "trainingTime": "53.8 - 39.4 - 25.3 - 12.3 (一杯)",
            "trainingComment": "【調教S・一変の鬼気配】1週前に松山弘平騎手騎乗でCW81.5-36.3-11.3の猛時計を叩き出して変貌を遂げ、最終も坂路53.8-12.3を真っ直ぐパワフルに登坂。池江師も「ガラッと変わった」と太鼓判。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "松山弘平",
                "time": "81.5 - 66.4 - 51.4 - 36.3 - 11.3",
                "state": "一杯・併せ先着",
                "grade": "S",
                "comment": "松山弘平騎手を背にCW6F81.5-ラスト11.3秒の破格の猛時計で併せ先着。前走から気配が一変する猛アピール。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "助手",
                "time": "53.8 - 39.4 - 25.3 - 12.3",
                "state": "一杯・単走",
                "grade": "A+",
                "comment": "馬場の真ん中をブレないフォームで駆け上がりラスト12.3秒。1週前の猛追いで完全にスイッチが入り、絶好調期の姿に戻った。"
            },
            "strengths": "【調教S・1週前CW11.3秒＆最終坂路12.3秒】叩き2戦目で完全に別馬のような動きへ変貌。ダート全12戦掲示板＆中京1800m圧勝歴がある舞台で8枠16番から一発を狙う。",
            "concerns": "8枠16番の大外枠を引いてしまったため、先行主張する際にどこまで外々を回らされずハナ・番手を取り切れるかが最大の鍵。",
            "campComment": {
                "rating": "S",
                "confidenceLabel": "一変ムード・完全復調",
                "trainer": "池江泰寿 調教師",
                "trainerComment": "「動きは良かったです。先週の追い切りでガラッと変わりました。いいときの状態に戻っています。左回りも1800メートルも悪くない条件なので改めて期待しています」",
                "jockey": "松山弘平 騎手",
                "jockeyComment": "「1週前に乗せてもらって前回からガラッと変わった感触があり、『これは走る』と感じた。自分のリズムで行き切れれば中京1800mでも楽しみ」"
            }
        },
        "ウィルソンテソーロ": {
            "trainingGrade": "A",
            "trainingCourse": "美浦W",
            "trainingTime": "84.9 - 67.2 - 51.9 - 37.6 - 12.0 (馬なり)",
            "trainingComment": "【調教A・気合セーブしつつ昨年以上】1週前は川田将雅騎手騎乗で5F68.0-12.3単走、最終はバトルクライと併せて見た目わずかに遅れたが「昨年2着時より動きは良い」と手応え十分。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦W (良)",
                "jockey": "川田将雅",
                "time": "68.0 - 53.0 - 38.5 - 12.3",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "川田将雅騎手が騎乗しリラックスしたフォームで活気ある動き。負荷を掛けすぎず気性面に配慮した理想的な1週前調整。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "美浦W (良)",
                "jockey": "助手",
                "time": "84.9 - 67.2 - 51.9 - 37.6 - 12.0",
                "state": "馬なり・併せ遅れ",
                "grade": "A",
                "comment": "同厩舎バトルクライに手応えやや劣勢に見えたが、直線での手前替えや首と脚の連動性は昨年2着時より明確に上。"
            },
            "strengths": "【調教A・3年連続2着からの悲願ラストラン】前走から立ち上げが楽で状態上向き。得意の中京1800m×川田将雅騎手の手綱で引退レース有終の美を飾る態勢。",
            "concerns": "外目の6枠12番に入り、7歳秋3戦目でトップスピードの持続力が問われた際に若い強豪たちの決め手を受け止め切れるか。",
            "campComment": {
                "rating": "A",
                "confidenceLabel": "引退レース・状態良好で悲願へ",
                "trainer": "高木登 調教師",
                "trainerComment": "「もともと調教で派手に動くタイプではないし遅れは気にしない。前走時より立ち上げがラクで調整しやすく、秋2戦使って状態も上がっている。このレースは連続2着続きですからね、引退レースで何とか良い結果が出てくれれば」",
                "jockey": "川田将雅 騎手",
                "jockeyComment": "「1週前に跨って状態はしっかり確認できた。中京1800mの舞台はこの馬が一番走りやすい条件。最後に一番いい結果を届けられるようベストを尽くしたい」"
            }
        },
        "ラムジェット": {
            "trainingGrade": "A+",
            "trainingCourse": "栗東CW",
            "trainingTime": "82.8 - 67.0 - 52.0 - 37.3 - 11.6 (単走)",
            "trainingComment": "【調教A+・1週前6F78.3秒の衝撃】1週前に栗東CW6F78.3-11.9という破格の猛時計を叩き出し、最終もCW82.8-11.6を単走で鋭く伸びた。ゲート練習とポリ併用の一変仕様で好気配。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "三浦皇成",
                "time": "78.3 - 64.1 - 50.4 - 36.4 - 11.9",
                "state": "一杯・単走",
                "grade": "S",
                "comment": "6ハロン78.3秒という規格外の猛時計をマークしラストも11.9秒でまとめる圧倒的なエンジン。左回りに向けて完全覚醒ムード。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東CW (良)",
                "jockey": "助手",
                "time": "82.8 - 67.0 - 52.0 - 37.3 - 11.6",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "1週前に十分過ぎる負荷を掛けたため今週は単走でリズムと終いの反応を確認。ラスト11.6秒でシャープに伸び馬体も良化。"
            },
            "strengths": "【調教A+・自己ベスト級6F78.3秒で大変身気配】中間のゲート練習と調教工夫（CW・ポリ・坂路併用）で左回りへの適性が最高レベルに引き上がった注目穴馬。",
            "concerns": "スタートの出遅れ癖が最大の課題。後方からの差し一辺倒になりやすく、前が止まらない中京の高速ダートで4コーナーから捌き切れるか。",
            "campComment": {
                "rating": "A+",
                "confidenceLabel": "調整工夫＆左回り替わりで一変期待",
                "trainer": "松永幹夫 調教師",
                "trainerComment": "「いつもと変わらずいい状態。スタートが良くないので、中間はゲート練習を入念に行っています。前回まではCW中心だったけど、ポリトラックに入れたり坂路を上がったり工夫しています。左回りの方がいいので変わって欲しい」",
                "jockey": "三浦皇成 騎手",
                "jockeyComment": "「1週前にCWで素晴らしい時計が出たし、力強さは本当に魅力。課題のスタートを決めてスムーズな位置で運べれば末脚は通用する」"
            }
        },
        "ヴァルツァーシャル": {
            "trainingGrade": "A",
            "trainingCourse": "美浦坂路",
            "trainingTime": "53.2 - 38.7 - 25.0 - 12.1 (馬なり)",
            "trainingComment": "【調教A・坂路終い12.1秒の一直線加速】1週前に坂路53.9-12.5併せ同入、最終は坂路単走で1週前を上回る53.2-12.1を馬なりマーク。7歳でも衰え知らずで最内1番枠から一発を狙う。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦坂路 (良)",
                "jockey": "助手",
                "time": "53.9 - 39.6 - 25.7 - 12.5",
                "state": "馬なり・併せ同入",
                "grade": "B+",
                "comment": "美浦坂路で無理なくリズム重視の併せ馬。12.5秒でスムーズに登坂し、連戦の疲れを見せない安定感。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "美浦坂路 (良)",
                "jockey": "助手",
                "time": "53.2 - 38.7 - 25.0 - 12.1",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "真一文字に坂路を駆け上がり余力残しのままラスト12.1秒の加速ラップ。好調キープかつ左回り得意な1枠1番を活かす態勢。"
            },
            "strengths": "【調教A・坂路12.1秒＆絶好の最内1番枠】夏から使われつつ全く疲れを見せず最終は自己流の鋭い伸び。東京V実績ある左回り×イン経済コースで展開がハマれば。",
            "concerns": "G1のトップクラス相手では決め手比べでワンパンチ見劣るため、1番枠から砂を被って怯まずインで脚を溜められるかが条件。",
            "campComment": {
                "rating": "A",
                "confidenceLabel": "好調維持・内枠ロスなく一発",
                "trainer": "高木登 調教師",
                "trainerComment": "「夏場からコンスタントに使っていて疲れをケアしながらですが順調そのもの。最終の坂路も軽快な加速で状態は引き続き良好。左回りは得意だし展開ひとつで上位食い込みを狙いたい」",
                "jockey": "斎藤新 騎手",
                "jockeyComment": "「手応えも悪くなく順調に調整できた。最内1番枠を引けたのでロスなく立ち回って直線の末脚に賭けたい」"
            }
        },
        "バトルクライ": {
            "trainingGrade": "A+",
            "trainingCourse": "美浦W",
            "trainingTime": "66.7 - 51.5 - 37.1 - 11.9 (強め)",
            "trainingComment": "【調教A+・ウィルソンテソーロに先着の穴気配】1週前に美浦W66.7-11.9で併せ先着、最終も同厩のJpnI馬ウィルソンテソーロを2馬身追走し、原騎手が抑えるのに苦労する手応えで半馬身先着！",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦W (良)",
                "jockey": "原優介",
                "time": "66.7 - 51.5 - 37.1 - 11.9",
                "state": "馬なり・併せ先着",
                "grade": "A",
                "comment": "美浦Wコースで素軽い動きを見せ11.9秒で併せ先着。叩かれた効果で反応が良化し活気が出てきた。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "美浦W (良)",
                "jockey": "原優介",
                "time": "66.7 - 51.6 - 37.2 - 11.9",
                "state": "強め・併せ半馬身先着",
                "grade": "A+",
                "comment": "G1級ウィルソンテソーロを2馬身追走して直線内から引っ張り切れない抜群の手応えで先着。一変気配漂う穴の特注追い切り。"
            },
            "strengths": "【調教A+・僚馬ウィルソンテソーロをアオる絶好動き】叩き2戦目で活気が劇的に向上。原優介騎手も前走以上の手応えを掴んでおり、1800mの末脚勝負で波乱を演出する気配。",
            "concerns": "1800mの距離は初挑戦となり、道中の折り合いを保って最後まで脚を使えるか、G1の厳しいペースへの対応力が課題。",
            "campComment": {
                "rating": "A+",
                "confidenceLabel": "活気大幅UP・状態面の穴馬",
                "trainer": "高木登 調教師",
                "trainerComment": "「久々を一度叩いて活気がグッと戻ってきたのは明らか。ウィルソンテソーロとの併せ馬でも前向きさを見せていい動きでした。初距離ですがしまい勝負が活かせれば」",
                "jockey": "原優介 騎手",
                "jockeyComment": "「併せ馬で引っ張り切れないくらいの手応えがあって先着。前走時より明らかに感触が良くなっており、1800mでも終いの切れを活かしたい」"
            }
        },
        "ルヴァレドクール": {
            "trainingGrade": "A",
            "trainingCourse": "美浦坂路",
            "trainingTime": "53.3 - 39.6 - 25.6 - 12.3 (馬なり)",
            "trainingComment": "【調教A・2週連続坂路12秒前半の好気配】1週前に美浦坂路53.2-12.2、最終も53.3-12.3と2週連続で終い12秒前半の均整の取れたフォームを披露。手塚貴徳師も高く評価。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦坂路 (良)",
                "jockey": "助手",
                "time": "53.2 - 38.9 - 25.3 - 12.2",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "美浦坂路を力強く駆け上がりラスト12.2秒の好ラップ。気合乗りとフットワークのバランスが抜群。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "美浦坂路 (良)",
                "jockey": "助手",
                "time": "53.3 - 39.6 - 25.6 - 12.3",
                "state": "馬なり・単走",
                "grade": "A",
                "comment": "均整の取れたフォームで終いまでしっかり伸び12.3秒。1週前に続いて好調ぶりをアピールしG1の舞台へ態勢万全。"
            },
            "strengths": "【調教A・2週連続美浦坂路で抜群の安定感】手塚貴徳調教師のG1初制覇がかかる大一番へ向けてデキはハイレベル。マイル実績から1800m克服なら一発。",
            "concerns": "8枠15番の外枠を引いてしまい、1800mへの延長で序盤から外を回らされてスタミナを消耗するリスク。",
            "campComment": {
                "rating": "A",
                "confidenceLabel": "状態絶好・G1初挑戦で期待",
                "trainer": "手塚貴徳 調教師",
                "trainerComment": "「1週前・最終と坂路で安定していいラップを刻めており、状態の良さは間違いありません。力をつけている今なら中京1800mのG1でも楽しみはあります」",
                "jockey": "石川裕紀人 騎手",
                "jockeyComment": "「外目の枠にはなりましたが、馬の気配自体はすごく良い。リズム良く運んで持ち味の決め手を引き出せれば」"
            }
        },
        "ペリエール": {
            "trainingGrade": "B+",
            "trainingCourse": "美浦W",
            "trainingTime": "81.0 - 65.8 - 52.0 - 38.3 - 12.1 (強め)",
            "trainingComment": "【調教B+・武豊騎手騎乗＆長め追いで立て直し】1週前は美浦Wでラスト11.7秒の鋭伸、最終は武豊騎手を背にW6F81.0を出し併せ遅れも均整の取れた走りで下地は整った。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "美浦W (良)",
                "jockey": "助手",
                "time": "82.4 - 66.8 - 52.1 - 37.6 - 11.7",
                "state": "強め・併せ先着",
                "grade": "A",
                "comment": "美浦ウッドで終い重点に追われ11.7秒のシャープな伸び脚。南部杯からの立て直しは順調に進む。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "美浦W (良)",
                "jockey": "武豊",
                "time": "81.0 - 65.8 - 52.0 - 38.3 - 12.1",
                "state": "強め・併せ遅れ",
                "grade": "B+",
                "comment": "初コンビの武豊騎手が跨がり折り合い重視でW6F81.0。相手に対し体勢不利でゴールも、全体の時計は出ており折り合いスムーズ。"
            },
            "strengths": "【調教B+・名手武豊騎手との新コンビ】1週前W11.7秒・最終も全体81.0秒と入念に乗り込まれ立て直し完了。4枠8番の真ん中枠から距離延長で新味発揮。",
            "concerns": "本質的に東京マイル向きのスピード型で、中京ダート1800mのタフな急坂2回越えで終いの踏ん張りが利くかどうか。",
            "campComment": {
                "rating": "B+",
                "confidenceLabel": "武豊騎手新コンビで距離延長に期待",
                "trainer": "黒岩陽一 調教師",
                "trainerComment": "「前走の南部杯は全体のペースがよどみなく流れて追走するだけで忙しかった感じ。200mの距離延長と中京替わりで、立ち回りひとつで最後まで脚は使えるはずです」",
                "jockey": "武豊 騎手",
                "jockeyComment": "「追い切りに跨って素直で乗りやすい印象を受けた。折り合いもスムーズだったし、レースで自分の形に持ち込んで持ち味を活かしたい」"
            }
        },
        "テンカジョウ": {
            "trainingGrade": "B+",
            "trainingCourse": "栗東CW",
            "trainingTime": "80.8 - 65.9 - 51.7 - 37.3 - 12.2 (馬なり)",
            "trainingComment": "【調教B+・叩き良化型でCW全体80.8秒の好時計】1週前にCW83.3-12.2、最終は馬なり単走でCW6F80.8-12.2の滑らかな動き。稽古は地味でもJBCレディスクラシック叩き良化。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "助手",
                "time": "83.3 - 67.0 - 51.4 - 36.8 - 12.2",
                "state": "馬なり・単走",
                "grade": "B+",
                "comment": "栗東CWコースで長めから単走調整。派手さはないもののリズム良く走れており前走からの上積み基調。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東CW (良)",
                "jockey": "助手",
                "time": "80.8 - 65.9 - 51.7 - 37.3 - 12.2",
                "state": "馬なり・単走",
                "grade": "B+",
                "comment": "濃霧の中ながら馬なりで全体80.8秒の好時計をマークし滑らかな身のこなし。実戦向きで高いレベルを維持。"
            },
            "strengths": "【調教B+・2枠3番好枠＆池添騎手】稽古は地味でもCW全体80.8秒と中身の濃い調整。一度使われた上昇度と内枠立ち回りで昨年7着以上の着順を狙う。",
            "concerns": "JRA牡馬の一線級相手では力量面で一歩譲る上、ゲート難が課題。内枠3番で出遅れるとリカバリーが厳しくなる。",
            "campComment": {
                "rating": "B+",
                "confidenceLabel": "叩き上向き・ゲート決まれば",
                "trainer": "岡田稲男 調教師",
                "trainerComment": "「状態はいい意味で変わらず高い水準にありますが、レースを一度使ってさらに良くなってきていますよ。前走は力を出し切れなかったし、ゲートがポイントになるので五分に出て改めて期待したい」",
                "jockey": "池添謙一 騎手",
                "jockeyComment": "「好枠の2枠3番を引けたのはプラス。あとはスタートをしっかり決めて、牝馬ながら食い下がる走りを見せたい」"
            }
        },
        "ハピ": {
            "trainingGrade": "B+",
            "trainingCourse": "栗東坂路",
            "trainingTime": "55.5 - 40.6 - 26.1 - 12.8 (一杯)",
            "trainingComment": "【調教B+・ダノンフィーゴ回避で執念の繰り上がり参戦】1週前にCW83.1-11.6強め、最終は坂路でアウトレンジを0.6秒追走し0.2秒先着の12.8秒。過去当レース3着実績の舞台へ気配良。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "助手",
                "time": "83.1 - 68.2 - 53.1 - 37.4 - 11.6",
                "state": "強め・単走",
                "grade": "B+",
                "comment": "栗東CWでしっかりと追われラスト11.6秒。7歳ながら脚元の捌きは力強く出走態勢を整えていた。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "助手",
                "time": "55.5 - 40.6 - 26.1 - 12.8",
                "state": "一杯・併せ0.2秒先着",
                "grade": "B+",
                "comment": "併走相手（アウトレンジ）を0.6秒追走しラスト12.8秒で0.2秒先着。前向きさがあり急遽の繰り上がりでもしっかり戦えるデキ。"
            },
            "strengths": "【調教B+・過去3着実績＆併せ先着】補欠から繰り上がり出走ながら1週前CW11.6秒・最終坂路併せ先着と抜かりのない仕上がり。中京1800m実績は豊富。",
            "concerns": "7枠14番の外枠に入った上、近走の決定力不足。展開が向いて消耗戦になり内を突けるかどうか。",
            "campComment": {
                "rating": "B+",
                "confidenceLabel": "繰り上がり参戦でも態勢万全",
                "trainer": "大久保龍志 調教師",
                "trainerComment": "「繰り上がりでの出走となりましたが、中間の調教でCW・坂路ともにしっかり乗れており良い気配を保っています。実績のある中京舞台ですし持ち味の末脚を活かしてくれれば」",
                "jockey": "岩田望来 騎手",
                "jockeyComment": "「併せ馬でも先着していて状態は安定している。外枠になりましたが自分の脚を信じて直線勝負に懸けたい」"
            }
        },
        "パイロマンサー": {
            "trainingGrade": "B",
            "trainingCourse": "栗東坂路",
            "trainingTime": "54.3 - 39.5 - 25.7 - 12.8 (強め)",
            "trainingComment": "【調教B・ルメール騎手騎乗もやや地味な反応】1週前CWで一杯に追われ、最終は坂路で併せ馬を先着（54.3-12.8）。馬体重増ながら中身は変わらぬ安定感だが集中力に課題も。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "川又賢治",
                "time": "84.0 - 68.1 - 52.8 - 37.5 - 12.0",
                "state": "一杯・併せ同入",
                "grade": "B",
                "comment": "栗東CWで一杯に追われ僚馬ヴェルミセルと同入。負荷は十分だが反応はややズブめ。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "助手",
                "time": "54.3 - 39.5 - 25.7 - 12.8",
                "state": "強め・併せ先着",
                "grade": "B",
                "comment": "坂路で併せ相手をパスする際に前向きさを見せたが、終いはやや脚勢が鈍り気味で12.8秒。大きく変わった印象は薄い。"
            },
            "strengths": "【調教B・2枠4番好枠＆名手C.ルメール騎手】3歳世代上位の実力馬が絶好の内枠4番にルメール騎手を配した一戦。馬体増も太め感なくロスなく運べれば。",
            "concerns": "調教の反応が前走JDC時と比べやや控えめで、古馬G1一線級のスピード勝負に3歳の今どこまで対応できるかが焦点。",
            "campComment": {
                "rating": "B",
                "confidenceLabel": "状態平行線・内枠ルメールで前進期す",
                "trainer": "吉村圭司 調教師（山口助手）",
                "trainerComment": "「体重は少し増えていますが、この中間もいい意味で変わっていません。前走のジャパンダートクラシックの経験を糧に、ルメール騎手で古馬相手にどこまでやれるか」",
                "jockey": "C.ルメール 騎手",
                "jockeyComment": "「良い2枠4番に入れたのでリズム良く内々を立ち回りたい。3歳馬ですが能力は高いのでスムーズなら楽しみです」"
            }
        },
        "ドンインザムード": {
            "trainingGrade": "B",
            "trainingCourse": "栗東坂路",
            "trainingTime": "54.7 - 39.4 - 25.1 - 12.6 (馬なり)",
            "trainingComment": "【調教B・坂路単走で平行線の仕上げ】1週前CW・坂路調整を経て、最終は坂路で単走54.7-12.6の馬なり調整。派手な動きはないもののレパードS勝ちの1800mへ無難に整えた。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "荻野極",
                "time": "84.5 - 68.8 - 53.6 - 38.2 - 12.4",
                "state": "馬なり・単走",
                "grade": "B",
                "comment": "荻野極騎手を背にCWで軽めの確認。強い負荷は見送られ平行線の気配。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東坂路 (良)",
                "jockey": "助手",
                "time": "54.7 - 39.4 - 25.1 - 12.6",
                "state": "馬なり・単走",
                "grade": "B",
                "comment": "馬なり単走で54.7-12.6と無難にまとめた。大きく上昇する気配まではないが前走大敗のダメージは抜けた。"
            },
            "strengths": "【調教B・1枠2番＆レパードS制覇の1800m巧者】武蔵野S大敗から得意の1800mへ距離延長。1枠2番の内枠からロスなく立ち回っての巻き返しを狙う。",
            "concerns": "中間の追い切り内容が全体的に軽めで、古馬ダートG1の最高峰メンバーを相手に一変までの迫力はやや物足りない。",
            "campComment": {
                "rating": "B",
                "confidenceLabel": "得意1800m戻りで巻き返し狙う",
                "trainer": "今野貞一 調教師",
                "trainerComment": "「前走はワンターンのマイルが合いませんでしたが、ダメージはなくメニュー通り順調です。レパードSを勝っている1800mに替わるのは好材料」",
                "jockey": "荻野極 騎手",
                "jockeyComment": "「1枠2番から流れに乗ってリズム良く進められれば。1800mの舞台でこの馬の粘り強さを引き出したい」"
            }
        },
        "カズタンジャー": {
            "trainingGrade": "C",
            "trainingCourse": "栗東CW",
            "trainingTime": "86.1 - 69.9 - 54.6 - 38.1 - 11.8 (一杯)",
            "trainingComment": "【調教C・2週連続併せ遅れも終い11.8秒】1週前CW7F98.6-12.8併せ遅れ、最終もCW86.1-11.8一杯も併せ遅れ。稽古駆けしないタイプだが全体の推進力はやや見劣る。",
            "workoutOneWeek": {
                "date": "11/26(水)",
                "course": "栗東CW (稍重)",
                "jockey": "田山旺佑",
                "time": "98.6 - 66.7 - 52.6 - 38.4 - 12.8",
                "state": "一杯・併せ遅れ",
                "grade": "C",
                "comment": "7ハロンから長めを乗られたが終い12.8秒で併せ遅れ。まだ全体の反応が重く良化途上。"
            },
            "workoutFinal": {
                "date": "12/02(水)",
                "course": "栗東CW (良)",
                "jockey": "田山旺佑",
                "time": "86.1 - 69.9 - 54.6 - 38.1 - 11.8",
                "state": "一杯・併せ遅れ",
                "grade": "B",
                "comment": "一杯に追われて終い11.8秒と脚は伸ばしたが併走相手には遅れ。雰囲気は上向きでもG1水準ではもう一押し欲しい。"
            },
            "strengths": "【調教C・長め乗り込みで左回り対応図る】田山旺佑騎手が2週続けて手綱を取り、左回りの中京舞台へ向けて長めから乗り込まれた。",
            "concerns": "2週連続で追い切り併せ遅れとスピード・迫力不足は否めず、G1の一線級相手では追走に手一杯になる懸念。",
            "campComment": {
                "rating": "B",
                "confidenceLabel": "雰囲気良化・左回り替わりに期待",
                "trainer": "新谷功一 調教師",
                "trainerComment": "「長めからしっかり乗り込んで負荷をかけています。まだ発展途上の面はありますが大舞台を経験させて成長につなげたい」",
                "jockey": "田山旺佑 騎手",
                "jockeyComment": "「1週前追い切りは長めから乗って欲しいという指示。目イチでやっても動く馬ではないけど、道中の雰囲気は良くなっていたし活気もあり少しずつ成長している感じ。左回りもいいと思います」"
            }
        }
    }
}


def _score_closing_lap(time_str):
    """追切時計文字列から終い1Fタイムを抽出し評価ランクを判定"""
    m = re.search(r'(\d{2}\.\d)(?!.*\d)', str(time_str or ''))
    if not m:
        return None, None
    last1f = float(m.group(1))
    if last1f <= 11.5:
        return 'S', last1f
    if last1f <= 11.9:
        return 'A+', last1f
    if last1f <= 12.3:
        return 'A', last1f
    if last1f <= 12.7:
        return 'B+', last1f
    return 'B', last1f


def fetch_live_workouts_and_camp_comments(race_meta, horse_names):
    """
    サンスポ競馬等の公開追い切り・陣営コメント記事を自動クロールし、
    該当G1出走馬の「最終追い切り」「一週前追い切り」「調教師・騎手コメント」を動的抽出する。
    """
    results = {}
    if not race_meta or not horse_names:
        return results

    race_kw = race_meta['name'].replace('ステークス', '').replace('ジュベナイルフィリーズ', '').replace('フューチュリティ', '')[:5]
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    article_urls = []
    try:
        req = urllib.request.Request('https://www.sanspo.com/race/', headers=headers)
        with urllib.request.urlopen(req, timeout=10) as resp:
            index_html = resp.read().decode('utf-8', errors='replace')
        links = re.findall(r'<a[^>]*href="(/race/article/[^"]+)"[^>]*>([\s\S]{0,220}?)</a>', index_html)
        seen = set()
        for href, txt in links:
            clean = re.sub(r'<[^>]+>', ' ', txt).strip()
            if race_kw in clean and any(k in clean for k in ['追', '調教', 'コメント', 'ドキュメント', '枠', '気配']):
                full_u = 'https://www.sanspo.com' + href
                if full_u not in seen:
                    seen.add(full_u)
                    article_urls.append((clean, full_u))
    except Exception:
        return results

    for title, url in article_urls[:10]:
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=8) as resp:
                art_html = resp.read().decode('utf-8', errors='replace')
            ps = re.findall(r'<p[^>]*>([\s\S]*?)</p>', art_html)
            body = '\n'.join(re.sub(r'<[^>]+>', '', p).strip() for p in ps if len(re.sub(r'<[^>]+>', '', p).strip()) > 10)
            if not body:
                continue

            is_oneweek_art = '1週前' in title or '１週前' in title

            for hname in horse_names:
                if hname not in body and hname not in title:
                    continue
                entry = results.setdefault(hname, {})

                # 馬名が登場する段落を抽出
                rel_paras = [para for para in body.splitlines() if hname in para]
                if not rel_paras and hname in title:
                    rel_paras = body.splitlines()[:3]
                chunk = ' '.join(rel_paras)

                # 調教師/騎手コメント（「...」）の抽出
                quotes = re.findall(r'((?:[^\s「。、]{2,10}(?:調教師|師|助手|騎手))[^「]{0,20}「([^」]{10,220})」|「([^」]{15,220})」[^。]{0,20}(?:調教師|師|助手|騎手))', chunk)
                for q_full, q1, q2 in quotes:
                    quote_text = q1 or q2
                    speaker_m = re.search(r'([^\s「。、]{2,10}(?:調教師|師|助手|騎手))', q_full)
                    speaker = speaker_m.group(1) if speaker_m else '陣営'
                    camp = entry.setdefault('campComment', {})
                    if '騎手' in speaker:
                        camp.setdefault('jockey', speaker)
                        if not camp.get('jockeyComment'):
                            camp['jockeyComment'] = f"「{quote_text}」"
                    else:
                        camp.setdefault('trainer', speaker)
                        if not camp.get('trainerComment'):
                            camp['trainerComment'] = f"「{quote_text}」"

                # 追い切りタイム抽出 (例: 81秒0－64秒9－50秒8－37秒0－11秒6 or 53.2-38.7-25.0-12.1)
                norm_chunk = chunk.replace('秒', '.').replace('－', '-').replace('─', '-').replace('―', '-')
                tm = re.search(r'(\d{2}\.\d(?:\s*-\s*\d{2}\.\d){2,4})', norm_chunk)
                if tm:
                    t_str = re.sub(r'\s+', ' ', tm.group(1)).replace(' -', ' -')
                    grade_est, l1f = _score_closing_lap(t_str)
                    course_m = re.search(r'(栗東|美浦)(C?W|坂路|ポリ)', chunk)
                    course_str = course_m.group(0) if course_m else 'トレセン'
                    wo_obj = {
                        'date': '直近追切',
                        'course': course_str,
                        'jockey': '騎手/助手',
                        'time': t_str,
                        'state': '併せ' if '併せ' in chunk else ('単走' if '単走' in chunk else '追切'),
                        'grade': grade_est or 'A',
                        'comment': rel_paras[0][:140] if rel_paras else title
                    }
                    if is_oneweek_art:
                        entry.setdefault('workoutOneWeek', wo_obj)
                    else:
                        entry.setdefault('workoutFinal', wo_obj)
                        entry.setdefault('trainingCourse', course_str)
                        entry.setdefault('trainingTime', t_str)
                        entry.setdefault('trainingGrade', grade_est or 'A')
        except Exception:
            continue

    return results


def enrich_race_workouts_and_camp(race_id, race_meta, starters_list, horse_db=None):
    """
    確定出走馬リストに対して、精査済みデータベース＋公開ニュース最新追切・陣営コメントを統合適用し、
    一週前追い切り・最終追い切り・陣営(調教師/騎手)評価を常に最新状態へ自動更新する。
    """
    r_id = str(race_id)
    curated = CURATED_WORKOUT_CAMP_DB.get(r_id, {})
    horse_names = [s.get('horseName') for s in starters_list if s.get('horseName')]

    live_scraped = {}
    if not curated or any(hn not in curated for hn in horse_names):
        live_scraped = fetch_live_workouts_and_camp_comments(race_meta, horse_names)

    grade_rank = {'S': 6, 'A+': 5, 'A': 4, 'B+': 3, 'B': 2, 'C': 1}
    inv_rank = {6: 'S', 5: 'A+', 4: 'A', 3: 'B+', 2: 'B', 1: 'C'}

    updated_count = 0
    for s in starters_list:
        hname = s.get('horseName', '')
        src = curated.get(hname) or {}
        live = live_scraped.get(hname) or {}

        # Merge curated (authoritative) + live scraped
        for k in ['trainingGrade', 'trainingCourse', 'trainingTime', 'trainingComment',
                  'workoutOneWeek', 'workoutFinal', 'strengths', 'concerns']:
            val = src.get(k) or live.get(k)
            if val:
                s[k] = val

        # Evaluate overall trainingGrade dynamically from workoutOneWeek & workoutFinal
        w1 = s.get('workoutOneWeek')
        wf = s.get('workoutFinal')
        if not src.get('trainingGrade') and (w1 or wf):
            g1 = grade_rank.get((w1 or {}).get('grade', 'B'), 2)
            gf = grade_rank.get((wf or {}).get('grade', 'B'), 2)
            blended = round(gf * 0.6 + g1 * 0.4)
            s['trainingGrade'] = inv_rank.get(blended, 'A')

        # Merge campComment (調教師・騎手コメント)
        camp_src = src.get('campComment') or {}
        camp_live = live.get('campComment') or {}
        if camp_src or camp_live:
            merged_camp = dict(s.get('campComment') or {})
            for ck, cv in camp_live.items():
                if cv and not merged_camp.get(ck):
                    merged_camp[ck] = cv
            for ck, cv in camp_src.items():
                if cv:
                    merged_camp[ck] = cv
            merged_camp.setdefault('rating', s.get('trainingGrade') or 'B+')
            merged_camp.setdefault('confidenceLabel', '順調・状態キープ')
            s['campComment'] = merged_camp
            updated_count += 1

    return updated_count
