#!/usr/bin/env python3
"""
GRAND STABLE - Automated JRA G1 Data Update Daemon & CLI
--------------------------------------------------------
Features:
1. Automated Gate Draw & Confirmed Starters scraping from NetKeiba for upcoming races (Thursdays/Fridays).
2. Automated Race Results & Official Payouts scraping from NetKeiba after race finish (Sundays).
3. Synchronization across entries_data, prediction_data, horse_data, index.html, and src/main.js.
4. Auto-build with Vite (npm run build).
5. Automatic Git commit, push, and GitHub Pages deployment.
"""

import sys
import os
import re
import json
import time
import datetime
import subprocess
import urllib.request
import urllib.error

try:
    from workout_camp_updater import enrich_race_workouts_and_camp
except ImportError:
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from workout_camp_updater import enrich_race_workouts_and_camp
    except ImportError:
        def enrich_race_workouts_and_camp(*args, **kwargs):
            return 0

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(APP_DIR, 'src')
INDEX_HTML = os.path.join(APP_DIR, 'index.html')
MAIN_JS = os.path.join(APP_DIR, 'src', 'main.js')
ENTRIES_JSON = os.path.join(APP_DIR, 'src', 'entries_data.json')
PAYOUTS_JSON = os.path.join(APP_DIR, 'src', 'payouts_data.json')
HIST_JS = os.path.join(APP_DIR, 'src', 'historical_results.js')
HORSE_JSON = os.path.join(APP_DIR, 'src', 'horse_data.json')
PRED_JSON = os.path.join(APP_DIR, 'src', 'prediction_data.json')
REVIEWS_JSON = os.path.join(APP_DIR, 'src', 'race_reviews_data.json')
RESULTS_JSON = os.path.join(APP_DIR, 'scripts', 'data', 'results_2026_all_17.json')
PUBLIC_DATA_DIR = os.path.join(APP_DIR, 'public', 'data')
LOG_FILE = os.path.join(APP_DIR, 'scripts', 'update.log')

JST = datetime.timezone(datetime.timedelta(hours=9))

def now_jst():
    """常に日本標準時(JST, naive)を返す（GitHub ActionsのUTC環境での9時間ズレを防止）"""
    return datetime.datetime.now(JST).replace(tzinfo=None)

# JRA 2026 G1 秋季レース NetKeiba レースコード定義
G1_SCHEDULE = [
    {
        'id': '16',
        'name': '天皇賞（秋）',
        'englishName': 'Tenno Sho (Autumn)',
        'date': '2026-11-01T15:40:00',
        'netkeiba_id': '202605041111',
        'location': '東京',
        'course': '芝 2000m'
    },
    {
        'id': '17',
        'name': 'エリザベス女王杯',
        'englishName': 'Queen Elizabeth II Cup',
        'date': '2026-11-15T15:40:00',
        'netkeiba_id': '202608050411',
        'location': '京都',
        'course': '芝 2200m'
    },
    {
        'id': '18',
        'name': 'マイルチャンピオンシップ',
        'englishName': 'Mile Championship',
        'date': '2026-11-22T15:40:00',
        'netkeiba_id': '202608050611',
        'location': '京都',
        'course': '芝 1600m'
    },
    {
        'id': '19',
        'name': 'ジャパンカップ',
        'englishName': 'Japan Cup',
        'date': '2026-11-29T15:40:00',
        'netkeiba_id': '202605050812',
        'special_id': '0122',
        'location': '東京',
        'course': '芝 2400m'
    },
    {
        'id': '20',
        'name': 'チャンピオンズカップ',
        'englishName': 'Champions Cup',
        'date': '2026-12-06T15:40:00',
        'netkeiba_id': '202607040211',
        'special_id': '0125',
        'location': '中京',
        'course': 'ダート 1800m'
    },
    {
        'id': '21',
        'name': '阪神ジュベナイルフィリーズ',
        'englishName': 'Hanshin Juvenile Fillies',
        'date': '2026-12-13T15:40:00',
        'netkeiba_id': '202609050411',
        'special_id': '0128',
        'location': '阪神',
        'course': '芝 1600m'
    },
    {
        'id': '22',
        'name': '朝日杯フューチュリティステークス',
        'englishName': 'Asahi Hai Futurity Stakes',
        'date': '2026-12-20T15:40:00',
        'netkeiba_id': '202609050611',
        'location': '阪神',
        'course': '芝 1600m'
    },
    {
        'id': '23',
        'name': 'ホープフルステークス',
        'englishName': 'Hopeful Stakes',
        'date': '2026-12-26T15:40:00',
        'netkeiba_id': '202606050711',
        'location': '中山',
        'course': '芝 2000m'
    },
    {
        'id': '24',
        'name': '有馬記念',
        'englishName': 'Arima Kinen',
        'date': '2026-12-27T15:40:00',
        'netkeiba_id': '202606050811',
        'location': '中山',
        'course': '芝 2500m'
    }
]

def log(msg):
    ts = now_jst().strftime('%Y-%m-%d %H:%M:%S JST')
    entry = f"[{ts}] {msg}"
    print(entry)
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(entry + "\n")
    except Exception:
        pass

def fetch_html(url, timeout=15):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            content = resp.read()
            for enc in ['utf-8', 'euc-jp', 'cp932']:
                try:
                    return content.decode(enc)
                except Exception:
                    continue
            return content.decode('utf-8', errors='ignore')
    except Exception as e:
        log(f"Fetch failed for {url}: {e}")
        return None

JOCKEY_MAP = {
    'バルザロー': 'M.バルザローナ',
    'バルザローナ': 'M.バルザローナ',
    'Ｍ．バルザローナ': 'M.バルザローナ',
    'ルメール': 'C.ルメール',
    'Ｃ．ルメール': 'C.ルメール',
    'プーシャン': 'A.プーシャン',
    'Ａ．プーシャン': 'A.プーシャン',
    'モレイラ': 'J.モレイラ',
    'Ｊ．モレイラ': 'J.モレイラ',
    'Ｃデムーロ': 'C.デムーロ',
    'Ｃデムー': 'C.デムーロ',
    'Ｃデム': 'C.デムーロ',
    'Ｃ．デムーロ': 'C.デムーロ',
    'デムーロ': 'C.デムーロ',
    'Ｍデムーロ': 'M.デムーロ',
    'Ｍデム': 'M.デムーロ',
    'ルメール': 'C.ルメール',
    'ルメー': 'C.ルメール',
    'Ｃ．ルメール': 'C.ルメール',
    '戸崎圭': '戸崎圭太',
    '戸崎': '戸崎圭太',
    '坂井瑠': '坂井瑠星',
    '坂井': '坂井瑠星',
    '川田将': '川田将雅',
    '川田': '川田将雅',
    '松山弘': '松山弘平',
    '松山': '松山弘平',
    '横山和': '横山和生',
    '横山武': '横山武史',
    '横山典': '横山典弘',
    'ビュイ': 'W.ビュイック',
    'ビュイック': 'W.ビュイック',
    'バルザ': 'M.バルザローナ',
    'マーカ': 'T.マーカンド',
    'モレイ': 'J.モレイラ',
    'スミヨ': 'C.スミヨン',
    'プーシ': 'A.プーシャン',
    'ムーア': 'R.ムーア',
    'トーレ': 'L.トーレス',
    '丹内祐': '丹内祐次',
    '古川吉': '古川吉洋',
    '荻野極': '荻野極',
    '高杉吏': '高杉吏麒',
    '吉村誠': '吉村誠之助',
    '武豊': '武豊',
    '川田': '川田将雅',
    '川田将雅': '川田将雅',
    '坂井': '坂井瑠星',
    '坂井瑠星': '坂井瑠星',
    '松山': '松山弘平',
    '松山弘平': '松山弘平',
    '西村淳': '西村淳也',
    '西村淳也': '西村淳也',
    '菅原明': '菅原明良',
    '菅原明良': '菅原明良',
    '岩田望': '岩田望来',
    '岩田望来': '岩田望来',
    '幸': '幸英明',
    '幸英明': '幸英明',
    '北村友': '北村友一',
    '北村友一': '北村友一',
    '浜中': '浜中俊',
    '浜中俊': '浜中俊',
    '三浦': '三浦皇成',
    '三浦皇成': '三浦皇成',
    '藤懸': '藤懸貴志',
    '藤懸貴志': '藤懸貴志',
    '田口': '田口貫太',
    '田口貫太': '田口貫太',
    '横山武': '横山武史',
    '横山典': '横山典弘',
    '横山和': '横山和生',
    '戸崎': '戸崎圭太',
    '鮫島駿': '鮫島克駿',
    '池添': '池添謙一',
    '池添謙': '池添謙一',
    '斎藤': '斎藤新',
    '石川': '石川裕紀人',
    '石川裕': '石川裕紀人',
    '原優': '原優介',
    '原': '原優介',
    '田山': '田山旺佑',
    '田山旺': '田山旺佑',
}

# Starter to authentic confirmed jockey override map
KNOWN_STARTER_JOCKEYS = {
    'テアオ': 'L.トーレス',
    'ファイアンクランツ': 'J.モレイラ',
    'ヘデントール': 'T.マーカンド',
    'クロワデュノール': 'C.デムーロ',
    'マスカレードボール': 'C.ルメール',
    'ダノンデサイル': '戸崎圭太',
    'アーバンシック': 'A.プーシャン',
    'ゴリアット': 'C.スミヨン',
    'カランダガン': 'M.バルザローナ',
    'オンブズマン': 'W.ビュイック',
    'エシカルダイヤモンド': '坂井瑠星',
    'ミニーホーク': 'R.ムーア',
    'メイショウタバル': '武豊',
    'コスモキュランダ': '丹内祐次',
    'ヴェルテンベルク': '横山典弘',
    'タガノデュード': 'M.デムーロ',
    'シェイクユアハート': '古川吉洋',
    'エキサイトバイオ': '荻野極',
    'アルマヴェローチェ': '岩田望来',
}

def clean_jockey_name(j):
    if not j:
        return '未定'
    j = j.replace('Ｍ．', 'M.').replace('Ｃ．', 'C.').replace('Ａ．', 'A.').replace('Ｊ．', 'J.').replace('Ｒ．', 'R.').replace('・', '.').strip()
    return JOCKEY_MAP.get(j, j)

# Contender Ranking Dynamic Scoring Constants
JOCKEY_BASE_SCORES = {
    'ルメール': 98, 'C.ルメール': 98, 'Ｃ．ルメール': 98, '川田': 97, '川田将雅': 97,
    '武豊': 96, 'C.デムーロ': 96, 'Ｃデムー': 96, 'モレイラ': 97, 'J.モレイラ': 97,
    'ムーア': 96, 'レーン': 96, 'スミヨン': 96, 'キング': 95, 'R.キング': 95, 'プーシャ': 93, 'A.プーシャン': 93,
    '戸崎': 95, '戸崎圭太': 95, '坂井': 94, '坂井瑠星': 94, '松山': 94, '松山弘平': 94,
    'バルザローナ': 95, 'M.バルザローナ': 95, '横山武': 93, '横山武史': 93,
    '岩田望': 92, '岩田望来': 92, '西村淳': 91, '西村淳也': 91, '菅原明': 91, '菅原明良': 91,
    'ビュイック': 95, 'W.ビュイック': 95, 'マーカンド': 94, 'T.マーカンド': 94,
    '横山典': 91, '横山典弘': 91, '佐々木大輔': 91, '津村明秀': 91, '津村': 91,
    '浜中俊': 90, '浜中': 90, '幸英明': 90, '幸': 90, '吉村誠之助': 89, '吉村': 89,
    '松若風馬': 88, '松若': 88, '田口': 88, '田口貫太': 88, '三浦': 89, '三浦皇成': 89,
    '小林美駒': 86, '国分恭介': 86, '藤懸貴志': 85,
    '荻野極': 86, '古川吉': 85, 'トーレス': 92, 'L.トーレス': 92, '丹内': 90, '丹内祐次': 90,
    '池添': 93, '池添謙一': 93, '横山和生': 93, '石川': 89, '石川裕紀人': 89,
    '斎藤新': 89, '斎藤': 89, '原優介': 87, '田山旺佑': 84
}

TRAIN_BASE_SCORES = {'S': 97, 'A+': 95, 'A': 92, 'B+': 88, 'B': 84, 'C': 78}

HORSE_CONCERNS_DATABASE = {
    # === ジャパンカップ (G1) ===
    "ヘデントール": "ゲート出遅れ癖があり、最内1番枠で出負けすると包まれて位置取りを大きく落とす危険性。前半の追走スピードが遅く、府中の超高速マイル並みのスピード決着になると置かれるリスク大。極限の上がり33秒前半の切れ味勝負ではトップクラスの瞬発力に見劣る。",
    "コスモキュランダ": "右回りの小回り・中回りでマクリを決める競馬を得意としており、左回りの東京コースは日本ダービー6着以来。直線の長い府中では早めのマクリが通用しにくく、直線だけの純粋なキレ味比べになると切れ負けする懸念。内枠から外へ持ち出すコース取りも課題。",
    "メイショウタバル": "最大の敵は自身の激しい気性面。テンに速い馬が揃った中で武豊騎手が折り合いをつけられるかが最大の焦点で、競りかけられてハナを争うと道中で力んで暴走するリスク。また、フランス凱旋門賞へのタフな遠征帰り初戦で、目に見えない長距離輸送の疲労やメンタル面の回復も懸念。",
    "クロワデュノール": "叩き良化型で前走秋天5着からの上積みはあるものの、本質は長く良い脚を使う持続力型。府中の良馬場で上がり32秒台後半〜33秒前半の極限のトップスピード勝負になった際、純粋な瞬発力比べでキレ負けするリスク。2枠4番の内枠で直線スムーズに進路を確保できるかも課題。",
    "シェイクユアハート": "好位からソツなく運ぶ競馬はできるが、今回は国内外の超一流G1馬が勢揃いし相手関係が一気に強化。決定打となる決め手に欠け、最後の一冠・勝負どころでの絶対的なスピードと瞬発力でG1馬たちに屈する可能性が高い。馬券圏内へは相当な前残り展開や他馬の自滅などの恩恵が必須。",
    "マスカレードボール": "前走天皇賞(秋)はスローペースで折り合いを欠いて11着大敗。気性的に繊細な面があり、馬群の中で包まれた際にリズムを崩すと直線の伸びを欠く脆さがある。2400mへの距離延長で道中の折り合いが最大の試練となり、道中で我慢が利かなかった場合は直線の失速が危惧される。",
    "ファイアンクランツ": "G1最高峰の舞台において重賞実績が乏しく、相手関係の急激な強化は明白。前走アルゼンチン共和国杯8着からの巻き返しを狙うが、トップクラス相手のタイトなペース追走で脚を使わされ、直線勝負どころで余力が残らない懸念。モレイラ騎手の手腕に期待も、地力面での壁は高い。",
    "オンブズマン": "欧州のタフで時計のかかる重い芝を中心に活躍してきた実績馬であり、日本の「超高速・硬い野芝」に対する適性は未知数。過去の欧州強豪馬の多くが府中の超高速レコード決着でスピード負けしており、追走で脚を削られるリスク。初の長期空輸・検疫を経た反動も懸念材料。",
    "カランダガン": "欧州最強クラスの中距離実績を誇るが、セン馬特有の気難しさとゲート内の立ち遅れ癖が最大の懸念。初来日のアウェイ環境、大観衆のファンファーレと歓声に包まれた東京競馬場の独特なパドック・輪乗りでテンションが上がらないか。日本の超高速レコード決着への純粋な適応力も未知数。",
    "ミニーホーク": "牝馬限定の欧州G1での実績が中心で、今回初めて日本の最高峰古馬・牡馬の一線級と直接対峙する力関係の壁。欧州の湿ったソフトな馬場での差し切りが持ち味であり、パンパンの良馬場で上がり33秒前後の高速ラップを刻む日本の芝でどこまでキレが持続するかは未知数。",
    "ヴェルテンベルク": "近走は重賞戦線でも善戦止まりで、G1メンバー相手では純粋なスピード能力と決定力で明白に見劣る。横山典弘騎手特有の後方ポツンからのイン差し・奇襲戦法がハマるかどうかの極端な展開待ちになりやすく、前が止まらない高速馬場や瞬発力戦では為す術なく終わるリスク。",
    "テアオ": "南米チリおよび北米ダートを中心に活躍してきた経歴で、世界最高峰の芝スピードが要求される東京芝2400mへの適性は極めて不透明。芝・ダートを問わず日本の超高速馬場への順応は容易ではなく、道中のペースに追走できず序盤から大きく置かれてしまう可能性が高い。",
    "アーバンシック": "スタートの出遅れ癖が慢性化しており、外枠7枠13番から立ち遅れると終始外々を回らされるか後方待機を余儀なくされる。エンジンのかかりが遅くズブい面があるため、直線向いてからのトップスピード突入までに時間がかかり、前の馬が止まらない東京の高速馬場では差し届かないリスク大。",
    "タガノデュード": "前走秋天4着は展開とコース取りが完璧に噛み合った激走で、再現性には疑問符。本質的には後方からのワンターン差し型で、2400mへの距離延長で道中の追走スタミナが持つかどうか。外枠7枠14番から直線だけで全馬を飲み込むには相当なハイペースと展開の助けが必要。",
    "エキサイトバイオ": "クラシックや古馬王道G1の一線級相手との対戦経験が浅く、総合力・スピード指数の両面で大きく水を開けられている。7枠15番の外枠から先行して粘り込むにしても、メイショウタバル等の作り出すペースについていけば直線で力尽き、控えてもキレ味で太刀打ちできない。",
    "ダノンデサイル": "ダービー圧勝・天皇賞秋制覇と実績は最上位だが、過去10年で勝利がない鬼門の「大外8枠16番」を引いてしまった点が最大の障壁。終始外々を回らされる距離ロスと風圧を受けるリスクがあり、道中で壁を作れず脚を溜められないと内をロスなく回った馬に足を掬われる死角。",
    "ゴリアット": "英キングジョージ圧勝のパワー型ステイヤーだが、本質は欧州のタフな重馬場・消耗戦に強い血統。大外8枠17番から日本の超高速芝に対応して終始外を回らされるのは大きなディスアドバンテージ。瞬発力勝負（上がり33秒台前半）になった際のキレ味不足で日本馬の決め手に屈する懸念。",
    "エシカルダイヤモンド": "大外8枠18番の最悪枠を引き、序盤から激しい距離ロスを強いられる。障害レースも走るタフな超長距離ステイヤーで、2400mのスピード戦への適性は明らかに不足。米BCターフでもスピード負けしており、東京の超高速レコード決着では道中ついて行くだけで手一杯になる懸念大。",

    # === チャンピオンズカップ (G1) ===
    "レモンポップ": "1800mへの距離延長と中京の急坂。マイルより1ハロン長く、目標にされるプレッシャーの中でラスト100mの踏ん張りが試される。",
    "ウィルソンテソーロ": "相手なりに好走するが勝ち切るための決定力。勝負どころでの進路取りと、仕掛けが早すぎた場合の末の甘さ。",
    "クラウンプライド": "同型のテーオードレフォンやレモンポップとのハナ争い。先行激化でハイペースに巻き込まれた際のスタミナ消耗。",
    "サンライズジパング": "スタートの出遅れ癖と、砂を被った際の走りのリズム。中京の小回り4コーナーで外へ振られる距離ロス。",
    "セラフィックコール": "序盤のダッシュ力不足による極端な後方待機。前が止まりにくい中京ダートで直線一気の脚質が届かないリスク。",
    "ヤマニンウルス": "初の古馬G1超一線級とのタイトなペース勝負。580kg超の超大型馬特有の叩き2戦目の反動と急坂での踏ん張り。",
    "ガイアフォース": "初めてのダートG1挑戦で、強烈なキックバック（砂被り）を浴びた際の嫌気と、パワー型ダート馬との競り合い。",
    "ペプチドナイル": "フェブラリーS覇者だが1800mへの距離延長は課題。道中で息が入れづらい中京のコーナーワークで脚が溜まるか。",
    "ハギノアレグリアス": "直線の追い比べでの決め手不足。7歳を迎えての絶対的なトップスピードの衰えと、斤量58kgでの瞬発力。",
    "ドゥラエレーデ": "芝ダート問わず先行力はあるが、G1でのワンパンチ不足。直線でジリ脚になり、切れ味鋭い差し馬に屈する傾向。",
    "メイショウハリオ": "加齢によるズブさと慢性的な出遅れ癖。後方から追い込む競馬一辺倒で、スロー〜ミドルの前残り展開に泣くリスク。",
    "ミックファイア": "南関東三冠馬だが中央の高速砂への適性と、歴戦の中央古馬G1馬との純粋なスピード差・追走スピードの壁。",
    "スレイマン": "重賞・オープンでの実績にとどまり、G1の激流ラップを好位で受け止めるタフネスに疑問符。",
    "テーオードレフォン": "単騎逃げに持ち込めないと脆い逃げ馬。同型馬に競りかけられてハナを譲った場合の失速。",
    "ミッキーファイト": "1番人気候補として他馬から徹底マークを受ける立場。中京ダート1800mの3〜4コーナーから急坂にかけて早めに動かされた際、外を回るロスをねじ伏せ切れるかが課題。",
    "ダブルハートボンド": "牝馬として牡馬一線級と斤量56kg・タフな中京ダート1800mで真っ向勝負するパワー比べ。前走までのリズムを崩さず砂を被っても怯まないメンタル面の維持が鍵。",
    "シルバーレシオ": "古馬ダートG1の最高峰メンバー相手にキャリア・実績面で一気の相手強化。C.デムーロ騎手の手腕で好位を取り切れるか、勝負どころのギアチェンジに追走できるかが試される。",
    "ロードクロンヌ": "重賞戦線で堅実な走りを見せる一方、G1タイトル奪取へはもう一皮剥ける決め手が必要。先行〜好位勢が揃ったメンバー構成で終いの伸び脚を維持できるかが課題。",
    "ムルソー": "逃げて持ち味を発揮するタイプだけに、同型先行馬との兼ね合いと中京1800mの厳しいラップ配分が焦点。道中で他馬に競りかけられた際のスタミナ消耗に警戒。",
    "ペリエール": "東京ダート1600m寄りのスピード型で、1800mへの距離延長と中京の急坂2回越えによる持久力勝負への対応力が課題。折り合いを欠くと直線で甘くなるリスク。",
    "ダノンフィーゴ": "短距離〜マイル戦のスピード適性が中心で、1800mのタフなダートG1で道中の溜めが利くかどうか。岩田望来騎手がロスなく脚を温存できる進路取りが求められる。",
    "パイロマンサー": "3歳馬ながら大舞台へ挑む勢いはあるが、歴戦の古馬ダートG1級とのフィジカル差と厳しいハイペース追走がハードル。揉まれずスムーズに運べるかがポイント。",
    "ルヴァレドクール": "重賞級の力量は秘めるものの、G1の厳しいペースになった際の追走スピードと直線でのもうひと伸びが課題。上位勢を逆転するには展開の助けが欲しい。",
    "ラムジェット": "極端な追い込み〜差し脚質のため、前が止まりにくい良馬場の中京ダートで直線だけで届くかどうかの展開待ち。3〜4コーナーでのスムーズな加速が生命線。",
    "ハピ": "善戦は多いが勝ち切る決定打に欠ける傾向。中京コースの適性はあるものの、近走の一線級との差を詰めるには内を突くなどロスのない立ち回りが必須。",
    "シゲルショウグン": "逃げ・先行でしぶとさを発揮するタイプで、G1の強力先行馬たちとハナ争いになった際に脚を温存できるかが焦点。控える形になった場合の脆さも懸念。",
    "アウトレンジ": "重賞勝ちの実績はあるが、中京の急坂とトップレベルの持続力勝負で最後まで踏ん張れるか。外枠に入った際の距離ロスや砂被りへの対応が課題。",
    "テンカジョウ": "牝馬限定の交流重賞で実績を積んできたが、今回は一線級のJRA牡馬が相手。男子G1のタフなラップと斤量差の中で直線どこまで食い下がれるか。",
    "カズタンジャー": "キャリア浅く格上挑戦の色合いが濃い。一線級の厳しいプレッシャーを受けながら砂を被る展開になった際、直線勝負で余力を残せるかが懸念材料。",
    "ヴァルツァーシャル": "追い込み一辺倒になりやすく、自身の脚を使えても前が止まらない展開だと掲示板止まりになりやすい。ハイペースで前が崩れる展開利が絶対条件。",
    "ナルカミ": "相手関係の大幅な強化に加え、大舞台特有のタイトな流れへの順応が課題。スタートを決めて中団前目で流れに乗れないと直線で差し届かない懸念。",
    "ルシュヴァルドール": "近走充実しているもののG1初挑戦で壁は厚い。ハイペースの消耗戦になった際、3〜4コーナーの勝負どころで置かれず追走できるかが鍵。",
    "シックスペンス": "芝マイル〜中距離からのダートG1参戦という異色の挑戦で、キックバックへの適性とダート特有のパワー勝負への対応力そのものが最大の未知数。",
    "グロリアムンディ": "近走の大敗続きでピーク時の推進力が戻っていない点。精神面での前向きさと調子の波。",
    "アーテルアストレア": "牡馬の一線級と斤量56kgで戦うパワーの差。揉まれ弱い面があり、内枠で砂を被った際の嫌気。",

    # === 有馬記念 (G1) ===
    "ドウデュース": "中山2500m特有のトリッキーなコース形態と、秋3戦目（秋天→JC→有馬）による過酷なローテーションの疲労蓄積。",
    "レガレイラ": "ゲート出遅れ癖と極端な後方待機。小回り中山の4コーナーで前が壁になり進路を失うリスク。",
    "スターズオンアース": "外枠を引いた際の距離ロスと、脚元の状態・休み明けでのコンディション維持。",
    "ジャスティンパレス": "直線での極限の瞬発力勝負になると見劣り。中山での早仕掛けのタイミング。",
    "ソールオリエンス": "右回りでのコーナリングのぎこちなさと、良馬場での高速決着への対応力。",
    "ブローザホーン": "パンパンの良馬場・超高速決着でのスピード不足。道悪やタフな馬場が欲しいタイプ。",
    "ベラジオオペラ": "2500mへの距離延長と、中山の急坂を2度越えるタフな消耗戦でのスタミナ。",
    "シンエンペラー": "勝ち切るための決定力不足。相手なりに走るが最後ワンパンチ足りない善戦マンの傾向。",
    "ディープボンド": "トップスピードの衰えと、若い世代との瞬発力の差。中山2500mでのスピード対応。",
    "アドマイヤテラ": "古馬超一線級との力関係と、G1のタイトなペースでの追走力。",
    "ネブラディスク": "G1トップクラスとの絶対的な地力・実績の開き。"
}

def compute_contender_ranking(race_id, starters_list, horse_db_data, race_meta=None):
    """
    調教・枠順・確定馬体重・斤量・鞍上・オッズ等の更新に完全連動して、
    6大ファクターおよび好走期待度スコア（compositeScore）を自動動的に再計算する。
    """
    items = []
    
    # レースの舞台設定
    loc = (race_meta.get('location') or '') if race_meta else ''
    crs = (race_meta.get('course') or '') if race_meta else ''
    
    for s in starters_list:
        hname = s.get('horseName', '')
        h_info = horse_db_data.get(hname, {})
        
        # 1. 調教評価 (Training: 20%) — 一週前追い切り＋最終追い切り＋陣営トーン統合評価
        tr_grade = s.get('trainingGrade') or h_info.get('trainingGrade') or 'B'
        tr_base = float(TRAIN_BASE_SCORES.get(tr_grade, 85))

        w1_grade = (s.get('workoutOneWeek') or {}).get('grade')
        wf_grade = (s.get('workoutFinal') or {}).get('grade')
        if w1_grade and wf_grade:
            s1 = TRAIN_BASE_SCORES.get(w1_grade, 85)
            sf = TRAIN_BASE_SCORES.get(wf_grade, 85)
            tr_base = tr_base * 0.5 + (sf * 0.6 + s1 * 0.4) * 0.5

        camp_rating = (s.get('campComment') or {}).get('rating')
        if camp_rating == 'S':
            tr_base += 1.5
        elif camp_rating == 'A+':
            tr_base += 1.0
        elif camp_rating == 'A':
            tr_base += 0.5
        
        # 当日確定馬体重・増減補正
        wt_diff = s.get('weightDiff')
        has_confirmed_wt = s.get('confirmedWeight') is not None
        if wt_diff is not None:
            try:
                diff_n = int(wt_diff)
                if 2 <= diff_n <= 4:
                    tr_base += 2.0  # 理想的な筋力増・好仕上がり
                elif -2 <= diff_n <= 1:
                    tr_base += 1.0  # 安定キープ
                elif diff_n >= 10:
                    tr_base -= 3.0  # 太め残り
                elif diff_n <= -8:
                    tr_base -= 3.0  # 馬体減・疲労
                elif 6 <= diff_n <= 8:
                    tr_base -= 1.0
            except ValueError:
                pass
        elif s.get('trainingWeightDiff'):
            try:
                diff_n = int(s['trainingWeightDiff'])
                if 2 <= diff_n <= 4:
                    tr_base += 1.5
                elif -2 <= diff_n <= 1:
                    tr_base += 1.0
            except ValueError:
                pass
        
        # 追切時計ボーナス
        ttime = s.get('trainingTime') or ''
        if ttime and any(f in ttime for f in ['11.0', '11.1', '11.2']):
            tr_base += 1.5
        elif ttime and any(f in ttime for f in ['11.3', '11.4']):
            tr_base += 0.5
            
        tr_score = min(99, max(70, round(tr_base)))
        
        # 2. 鞍上力 (Jockey: 20%)
        j_name = s.get('jockey') or ''
        j_base = 86
        for k, v in JOCKEY_BASE_SCORES.items():
            if k in j_name:
                j_base = v
                break
        
        # 斤量ボーナス
        try:
            load_val = float(s.get('load', 58))
            if load_val <= 54:
                j_base += 3.2
            elif load_val <= 55:
                j_base += 2.4
            elif load_val <= 56:
                j_base += 1.6
            elif load_val <= 57:
                j_base += 0.8
        except (ValueError, TypeError):
            pass
            
        j_score = min(99, max(70, round(j_base)))
        
        # 3. コース適性 & 枠順バイアス (Course: 15%)
        c_base = 90
        waku = s.get('waku')
        gate = s.get('gate')
        has_gate = (gate is not None and waku is not None)
        
        if has_gate:
            if '東京' in loc and '2400' in crs:
                # 東京芝2400m 枠順バイアス
                if waku == 1:
                    c_base += 3.5
                elif waku == 2:
                    c_base += 2.5
                elif waku in [3, 4]:
                    c_base += 1.2
                elif waku in [5, 6]:
                    c_base += 0.0
                elif waku == 7:
                    c_base -= 1.5
                elif waku == 8:
                    c_base -= 3.0
            elif '中京' in loc and 'ダート' in crs:
                # 中京ダート1800m
                if waku in [1, 2]:
                    c_base += 3.0
                elif waku in [3, 4]:
                    c_base += 1.5
                elif waku in [7, 8]:
                    c_base -= 3.0
            elif '中山' in loc and '2500' in crs:
                # 有馬記念 中山芝2500m
                if waku in [1, 2]:
                    c_base += 3.5
                elif waku in [3, 4]:
                    c_base += 2.0
                elif waku in [7, 8]:
                    c_base -= 3.5
            elif '京都' in loc and '1600' in crs:
                # 京都芝1600m
                if waku in [1, 2]:
                    c_base += 2.5
                elif waku in [3, 4]:
                    c_base += 1.5
                elif waku in [7, 8]:
                    c_base -= 2.0
            else:
                if waku in [1, 2]:
                    c_base += 2.0
                elif waku in [3, 4]:
                    c_base += 1.0
                elif waku in [7, 8]:
                    c_base -= 2.0
                    
        c_score = min(99, max(70, round(c_base)))
        
        # 4. 距離適性 (Distance: 15%) & 5. 前走評価 (PrevRace: 15%)
        odds_f = 99.0
        try:
            if s.get('odds'):
                odds_f = float(s['odds'])
        except (ValueError, TypeError):
            pass
            
        if odds_f <= 3.5:
            p_base, d_base = 96, 96
        elif odds_f <= 7.5:
            p_base, d_base = 94, 94
        elif odds_f <= 15.0:
            p_base, d_base = 91, 92
        elif odds_f <= 35.0:
            p_base, d_base = 88, 88
        else:
            p_base, d_base = 84, 84
            
        # 前走実績の精査連動 (career[0])
        career_list = h_info.get('career') or []
        if career_list:
            last_r = career_list[0]
            l_rank = str(last_r.get('rank', ''))
            l_race = last_r.get('race', '')
            if l_rank in ['1']:
                p_base = max(p_base, 96)
            elif l_rank in ['2', '3']:
                if any(g in l_race for g in ['GI', 'G1', 'GII', 'G2']):
                    p_base = max(p_base, 94)
                else:
                    p_base = max(p_base, 91)
            elif l_rank in ['4', '5'] and any(g in l_race for g in ['GI', 'G1']):
                p_base = max(p_base, 92)

        # 6. 血統適性 (Pedigree: 15%)
        ped_base = 89
        father = s.get('father') or (h_info.get('pedigree', {}).get('sire') if isinstance(h_info.get('pedigree'), dict) else '') or (h_info.get('bloodline', {}).get('father') if isinstance(h_info.get('bloodline'), dict) else '') or ''
        dam_sire = (h_info.get('pedigree', {}).get('damSire') if isinstance(h_info.get('pedigree'), dict) else '') or ''
        if any(f in father for f in ['スワーヴリチャード', 'キズナ', 'エピファネイア', 'ハーツクライ', 'ドゥラメンテ', 'ディープインパクト', 'コントレイル', 'サリオス', 'Too Darn Hot', 'Kingman', 'Dubawi', 'Night of Thunder', 'Ya Primo']):
            ped_base = 94
        elif any(f in father for f in ['キタサンブラック', 'モーリス', 'ロードカナロア', 'ルーラーシップ', 'シスキン', 'リオンディーズ', 'エフフォーリア', 'タワーオブロンドン', 'リアルインパクト', 'Frankel', 'Adlerflug']):
            ped_base = 92
        elif any(f in father for f in ['ドレフォン', 'ウインブライト', 'グレーターロンドン', 'ロジャーバローズ', 'ダノンスマッシュ']):
            ped_base = 90
        if any(d in dam_sire for d in ['ディープインパクト', 'ダイワメジャー', 'キングカメハメハ', 'クロフネ', 'Frankel']):
            ped_base = min(96, ped_base + 1)
            
        # 総合期待度スコア (compositeScore)
        comp = round(
            tr_score * 0.20 +
            j_score * 0.20 +
            c_score * 0.15 +
            d_base * 0.15 +
            p_base * 0.15 +
            ped_base * 0.15,
            1
        )
        
        # 分析コメント生成（既存の精査済みコメントがあれば優先）
        if s.get('strengths'):
            strengths_text = s['strengths']
        else:
            str_parts = []
            if has_gate:
                if waku in [1, 2]:
                    str_parts.append(f"【好枠{waku}枠{gate}番】最内経済コースをロスなく立ち回れる絶好条件。")
                elif waku in [3, 4]:
                    str_parts.append(f"【好位自在の{waku}枠{gate}番】馬群を見ながらスムーズに好位を取れる好枠。")
                    
            tr_comment = s.get('trainingComment') or ''
            if has_confirmed_wt:
                diff_str = f"({wt_diff}kg)" if wt_diff else ""
                str_parts.append(f"【当日馬体重{s['confirmedWeight']}kg{diff_str}】仕上がり万全。")
            elif s.get('trainingGrade') == 'S':
                str_parts.append(f"【調教S・抜けた動き】{tr_comment}")
            elif tr_comment:
                str_parts.append(tr_comment)
            else:
                j_name = s.get('jockey') or '鞍上'
                if odds_f <= 5.0:
                    str_parts.append(f"【上位評価({odds_f}倍)】{j_name}騎手とのコンビで{loc}{crs}の頂点を目指す実力上位馬。地力と総合力で堂々主役候補。")
                elif odds_f <= 15.0:
                    str_parts.append(f"【伏兵一角({odds_f}倍)】{j_name}騎手を配し一発の気配十分。{loc}{crs}の舞台条件が噛み合えば好勝負必至。")
                else:
                    str_parts.append(f"{j_name}騎手のエスコートでロスなく脚を溜め、{loc}{crs}の大舞台で一発上位食い込みを狙う。")
            strengths_text = " ".join(str_parts)

        if s.get('concerns'):
            concerns_text = s['concerns']
        elif hname in HORSE_CONCERNS_DATABASE:
            concerns_text = HORSE_CONCERNS_DATABASE[hname]
        elif h_info.get('concerns'):
            concerns_text = h_info['concerns']
        else:
            con_parts = []
            if has_gate and waku in [7, 8]:
                con_parts.append(f"外枠{waku}枠{gate}番から終始外々を回らされる距離ロスが課題。")
            elif has_gate and waku == 1:
                con_parts.append(f"最内{waku}枠{gate}番に入ったため、道中で馬群に包まれて進路が塞がるリスク。")
            if wt_diff:
                try:
                    diff_n = int(wt_diff)
                    if diff_n >= 10:
                        con_parts.append(f"馬体重+{diff_n}kgとやや太め残りの懸念。")
                    elif diff_n <= -8:
                        con_parts.append(f"馬体重{diff_n}kgと馬体減り・輸送の影響。")
                except ValueError:
                    pass
            if not con_parts:
                if 'ダート' in crs:
                    if odds_f <= 8.0:
                        con_parts.append(f"上位人気としてマークが厳しくなる中、{loc}{crs}の急坂・コーナーワークでスムーズに捌けるかが懸念。")
                    else:
                        con_parts.append(f"ダートG1の厳しいペースで砂を被りながらの追走と、一線級相手の直線での瞬発力比較が課題。")
                elif '3' in str(s.get('sexAge', '')):
                    con_parts.append(f"キャリア浅くG1のタイトな流れへの順応と、{loc}{crs}での折り合い・経験値の差が試金石。")
                else:
                    con_parts.append(f"{loc}{crs}の頂上決戦で展開やペースが厳しくなった際の持久力と、直線の進路取りが課題。")
            concerns_text = " ".join(con_parts)
        
        # stars calculation
        stars_str = '★★★★★' if comp >= 94 else ('★★★★☆' if comp >= 90 else ('★★★☆☆' if comp >= 86 else '★★☆☆☆'))
        
        item_entry = {
            'gate': gate,
            'waku': waku,
            'horseName': hname,
            'sexAge': s.get('sexAge', ''),
            'load': s.get('load', 58),
            'jockey': s.get('jockey', ''),
            'stable': s.get('stable', ''),
            'odds': s.get('odds', ''),
            'pop': s.get('pop'),
            'scores': {
                'training': tr_score,
                'jockey': j_score,
                'course': c_score,
                'distance': d_base,
                'prevRace': p_base,
                'pedigree': ped_base
            },
            'factors': {
                'workout': tr_score,
                'jockey': j_score,
                'course': c_score,
                'distance': d_base,
                'lastRace': p_base,
                'pedigree': ped_base
            },
            'compositeScore': comp,
            'totalScore': comp,
            'stars': stars_str,
            'strengths': strengths_text,
            'comment': strengths_text,
            'concerns': concerns_text
        }
        if s.get('confirmedWeight'):
            item_entry['confirmedWeight'] = s['confirmedWeight']
        if s.get('weightDiff'):
            item_entry['weightDiff'] = s['weightDiff']
        if s.get('trainingWeight'):
            item_entry['trainingWeight'] = s['trainingWeight']
        if s.get('lastRaceWeight'):
            item_entry['lastRaceWeight'] = s['lastRaceWeight']
        if s.get('trainingGrade'):
            item_entry['trainingGrade'] = s['trainingGrade']
        if s.get('trainingCourse'):
            item_entry['trainingCourse'] = s['trainingCourse']
        if s.get('trainingTime'):
            item_entry['trainingTime'] = s['trainingTime']
        if s.get('trainingComment'):
            item_entry['trainingComment'] = s['trainingComment']
        if 'workoutOneWeek' in s:
            item_entry['workoutOneWeek'] = s['workoutOneWeek']
        if 'workoutFinal' in s:
            item_entry['workoutFinal'] = s['workoutFinal']
        if 'campComment' in s:
            item_entry['campComment'] = s['campComment']
            
        items.append(item_entry)
        
    # compositeScore降順、同点ならオッズ順
    items.sort(key=lambda x: (x['compositeScore'], -(float(x['odds']) if x['odds'] else 999.0)), reverse=True)
    
    # ランク・推奨印付与
    for idx, item in enumerate(items):
        item['rank'] = idx + 1
        comp = item['compositeScore']
        if idx == 0:
            item['recommendedMark'] = '◎'
            item['grade'] = 'SS' if comp >= 95 else 'S+'
            item['gradeTag'] = '本命最有力'
        elif idx == 1:
            item['recommendedMark'] = '○'
            item['grade'] = 'S+' if comp >= 94 else 'S'
            item['gradeTag'] = '対抗筆頭'
        elif idx == 2:
            item['recommendedMark'] = '▲'
            item['grade'] = 'S'
            item['gradeTag'] = '単穴警戒'
        elif idx in [3, 4]:
            item['recommendedMark'] = '△'
            item['grade'] = 'S-' if comp >= 92 else 'A+'
            item['gradeTag'] = '連下候補'
        elif idx == 5:
            item['recommendedMark'] = '☆'
            item['grade'] = 'A+'
            item['gradeTag'] = '大穴警戒'
        else:
            item['recommendedMark'] = '-'
            item['grade'] = 'A' if comp >= 89 else ('B+' if comp >= 86 else 'B')
            item['gradeTag'] = '伏兵一考' if comp >= 87 else '連下候補'
            
    return items

def get_finished_race_ids():
    """結果確定済み(results_2026_all_17.json等に登録済み、または発走経過)のレースID集合を取得"""
    finished = {'16', '17', '18'}
    try:
        if os.path.exists(RESULTS_JSON):
            with open(RESULTS_JSON, 'r', encoding='utf-8') as f:
                res = json.load(f)
                for k, v in res.items():
                    if v and len(v) >= 3:
                        finished.add(str(k))
    except Exception:
        pass
    now = now_jst()
    for r in G1_SCHEDULE:
        try:
            if datetime.datetime.fromisoformat(r['date']) <= now:
                finished.add(str(r['id']))
        except Exception:
            pass
    return finished

def resolve_netkeiba_id(race):
    """レースのNetKeiba race_idを検証・解決（未確定開催回にも対応）"""
    primary_id = race['netkeiba_id']
    url = f"https://race.netkeiba.com/race/shutuba.html?race_id={primary_id}"
    html = fetch_html(url)
    if html and ('HorseList' in html or race['name'][:4] in html):
        return primary_id, html

    # special_idが定義されていれば特集ページから2026年の該当race_idを探索
    special_id = race.get('special_id')
    if special_id:
        sp_html = fetch_html(f"https://race.netkeiba.com/special/index.html?id={special_id}")
        if sp_html:
            candidates = sorted(set(re.findall(r'race_id=(2026\d{8})', sp_html)), reverse=True)
            for cid in candidates:
                c_html = fetch_html(f"https://race.netkeiba.com/race/shutuba.html?race_id={cid}")
                if c_html and race['name'][:4] in c_html:
                    log(f"Resolved NetKeiba race_id for {race['name']} via special page: {cid}")
                    return cid, c_html
    return primary_id, html

def fetch_netkeiba_odds(netkeiba_id):
    """
    NetKeiba公式オッズAPI (api_get_jra_odds.html) から単勝・複勝オッズ、人気、発表ステータスを取得。
    戻り値: (api_status, official_datetime, win_map, place_map)
      api_status: 'yoso'(想定オッズ) | 'middle'(発売中ライブオッズ) | 'result'(確定オッズ) | None
    """
    url = f"https://race.netkeiba.com/api/api_get_jra_odds.html?race_id={netkeiba_id}&type=1&action=init&output=json"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Referer': f'https://race.netkeiba.com/odds/index.html?race_id={netkeiba_id}'
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = resp.read().decode('utf-8', errors='replace')
            payload = json.loads(raw)
            api_status = payload.get('status')
            data = payload.get('data') or {}
            official_dt = data.get('official_datetime') or ''
            odds_obj = data.get('odds') or {}
            win_map = odds_obj.get('1') or {}
            place_map = odds_obj.get('2') or {}
            return api_status, official_dt, win_map, place_map
    except Exception as e:
        log(f"Odds API fetch note for {netkeiba_id}: {e}")
        return None, '', {}, {}

def update_all_contender_rankings(pred_data, horse_db):
    """
    全予定G1レースの出走予定馬・枠順・調教・馬体重に基づいて
    好走ランキングを一括動的再計算・同期（確定済・終了済レースは戦前評価を保存）
    """
    if not pred_data or 'races' not in pred_data:
        return False
    
    updated = False
    schedule_map = {r['id']: r for r in G1_SCHEDULE}
    active_id = str(pred_data.get('activeRaceId', '19'))
    finished_ids = get_finished_race_ids()
    
    for r_id, r_data in pred_data['races'].items():
        # 終了済・結果確定済レースの好走ランクは回顧比較用にレース直前の評価を保持
        if str(r_id) in finished_ids or r_data.get('status') == 'finished':
            continue
            
        starters = r_data.get('starters', [])
        if starters and len(starters) >= 5:
            race_meta = schedule_map.get(str(r_id))
            enrich_race_workouts_and_camp(r_id, race_meta, starters, horse_db)
            new_ranking = compute_contender_ranking(r_id, starters, horse_db, race_meta)
            r_data['contenderRanking'] = new_ranking
            if str(r_id) == active_id:
                pred_data['contenderRanking'] = new_ranking
            updated = True
            log(f"Synced dynamic contender ranking for Race {r_id} ({race_meta['name'] if race_meta else r_id}) [Starters: {len(new_ranking)}]")
            
    return updated

def parse_shutuba(html, netkeiba_id=None):
    """NetKeiba出馬表HTML + 公式オッズAPIから枠番、馬番、馬名、性齢、斤量、騎手、厩舎、オッズ、人気、馬体重を抽出"""
    starters = []
    rows = re.findall(r'<tr[^>]*class=\"[^\"]*HorseList[^\"]*\"[^>]*>([\s\S]*?)</tr>', html)
    if not rows:
        rows = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', html)

    api_status, official_dt, win_map, place_map = (None, '', {}, {})
    if netkeiba_id:
        api_status, official_dt, win_map, place_map = fetch_netkeiba_odds(netkeiba_id)

    has_gates = True
    for row in rows:
        # 取消・除外行のスキップまたは判定
        waku_m = re.search(r'class=\"[^\"]*Waku(\d)[^\"]*\"', row)
        gate_m = re.search(r'class=\"[^\"]*Umaban\d*[^\"]*\"[^>]*>(\d+)</td>', row)
        name_m = re.search(r'<span class=\"Horse_?Name\"[^>]*>[\s\S]*?<a[^>]*title=\"([^\"]+)\"', row)
        if not name_m:
            name_m = re.search(r'<span class=\"Horse_?Name\"[^>]*>[\s\S]*?<a[^>]*>([^<]+)', row)
        if not name_m:
            name_m = re.search(r'title=\"([^\"]+)\"[^>]*class=\"[^\"]*Horse_?Name', row)

        jockey_m = re.search(r'<td class=\"Jockey\"[^>]*>[\s\S]*?<a[^>]*title=\"([^\"]+)\"', row)
        if not jockey_m:
            jockey_m = re.search(r'<td class=\"Jockey\"[^>]*>[\s\S]*?<a[^>]*>([^<]+)</a>', row)

        trainer_m = re.search(r'<td class=\"Trainer\"[^>]*>[\s\S]*?<a[^>]*title=\"([^\"]+)\"', row)
        if not trainer_m:
            trainer_m = re.search(r'<td class=\"Trainer\"[^>]*>[\s\S]*?<a[^>]*>([^<]+)</a>', row)

        loc_m = re.search(r'<td class=\"Trainer\"[^>]*>[\s\S]*?<span class=\"Label\d*\">([^<]+)</span>', row)
        barei_m = re.search(r'<td class=\"Barei[^\"]*\"[^>]*>([^<]+)</td>', row)
        load_m = re.search(r'<td class=\"Txt_C\">([\d\.]+)</td>', row)
        odds_id_m = re.search(r'id=\"odds-\d+_([^\"]+)\"', row)
        odds_m = re.search(r'id=\"odds-\d+_[^\"]+\"[^>]*>([\d\.]+)</span>', row)
        pop_m = re.search(r'id=\"ninki-\d+_[^\"]+\"[^>]*>(\d+)</span>', row)
        weight_m = re.search(r'<td class=\"Weight\"[^>]*>([\s\S]*?)</td>', row)

        if name_m:
            horse_name = name_m.group(1).strip()
            if not horse_name or horse_name == '馬名':
                continue

            waku = int(waku_m.group(1)) if waku_m and waku_m.group(1).isdigit() else None
            gate = int(gate_m.group(1)) if gate_m and gate_m.group(1).isdigit() else None
            if gate is None:
                has_gates = False

            sex_age = barei_m.group(1).strip() if barei_m else '牡4'
            try:
                load = float(load_m.group(1).strip()) if load_m else 58.0
                if load.is_integer():
                    load = int(load)
            except Exception:
                load = 58

            jockey = clean_jockey_name(jockey_m.group(1) if jockey_m else '未定')
            trainer = trainer_m.group(1).strip() if trainer_m else '-'
            loc = loc_m.group(1).strip() if loc_m else ''
            stable = f"{trainer} ({loc})" if loc and f"({loc})" not in trainer else trainer

            # 1) HTMLからフォールバック抽出
            odds = odds_m.group(1).strip() if odds_m and odds_m.group(1) != '---.-' else None
            pop = int(pop_m.group(1).strip()) if pop_m and pop_m.group(1).isdigit() else None
            place_odds = None

            # 2) 公式オッズAPI (api_get_jra_odds.html) からの高精度取得（yoso / live / result全対応）
            oid = odds_id_m.group(1).strip() if odds_id_m else None
            gate_key = f"{gate:02d}" if gate is not None else None
            w_info = None
            p_info = None
            if gate_key and gate_key in win_map:
                w_info = win_map[gate_key]
            elif oid and oid in win_map:
                w_info = win_map[oid]

            if gate_key and gate_key in place_map:
                p_info = place_map[gate_key]
            elif oid and oid in place_map:
                p_info = place_map[oid]

            if w_info and isinstance(w_info, list) and len(w_info) >= 1:
                w_val = str(w_info[0]).strip()
                if w_val and w_val not in ('---.-', '0.0', ''):
                    odds = w_val
                if len(w_info) >= 3 and str(w_info[2]).isdigit():
                    pop = int(w_info[2])

            if p_info and isinstance(p_info, list) and len(p_info) >= 2:
                p_min = str(p_info[0]).strip()
                p_max = str(p_info[1]).strip()
                if p_min and p_max and p_min not in ('---.-', '') and p_max not in ('---.-', ''):
                    place_odds = f"{p_min} - {p_max}"

            # Horse weight if available on race day (handles NetKeiba <small>(+6)</small> etc.)
            weight_text = weight_m.group(1).strip() if weight_m else ''
            clean_wt = re.sub(r'<[^>]+>', '', weight_text).strip()
            confirmed_wt = None
            diff_wt = None
            wt_match = re.search(r'(\d{3})\s*(?:\(([\+\-]?\d+|[^\)]*)\))?', clean_wt)
            if wt_match and wt_match.group(1):
                confirmed_wt = int(wt_match.group(1))
                diff_val = wt_match.group(2)
                diff_wt = diff_val.strip() if diff_val else '±0'

            starters.append({
                'waku': waku,
                'gate': gate,
                'horseName': horse_name,
                'sexAge': sex_age,
                'load': load,
                'jockey': jockey,
                'stable': stable,
                'odds': odds,
                'placeOdds': place_odds,
                'pop': pop,
                'confirmedWeight': confirmed_wt,
                'weightDiff': diff_wt
            })

    if has_gates and len(starters) > 0 and all(s['gate'] is not None for s in starters):
        starters.sort(key=lambda x: (x['gate'] or 99))
        stage = 'gate_confirmed'
    else:
        # 枠順確定するまでは五十音順
        starters.sort(key=lambda x: x['horseName'])
        stage = 'starters_confirmed' if len(starters) <= 18 and len(starters) > 0 else 'entry_scheduled'

    # Normalize odds_status
    if api_status == 'result':
        odds_status = 'final'
    elif api_status and api_status != 'yoso' and any(s.get('odds') for s in starters):
        odds_status = 'live'
    else:
        odds_status = 'estimated'

    return starters, stage, odds_status, official_dt

def fetch_shutuba_past_info(netkeiba_id):
    """NetKeiba過去走付き出馬表(shutuba_past.html)から各馬の前走馬体重・父馬名を自動抽出"""
    info = {}
    url = f"https://race.netkeiba.com/race/shutuba_past.html?race_id={netkeiba_id}"
    html = fetch_html(url)
    if not html:
        return info
    rows = re.findall(r'<tr[^>]*class=\"HorseList[^\"]*\"[^>]*>([\s\S]*?)</tr>', html)
    for r in rows:
        nm = re.search(r'<div class=\"Horse02\"[^>]*>[\s\S]*?<a[^>]*>([^<]+)</a>', r)
        if not nm:
            continue
        hname = nm.group(1).strip()
        father_m = re.search(r'<div class=\"Horse01[^\"]*\">([^<]+)</div>', r)
        past = re.search(r'<td class=\"Past[^\"]*\"[^>]*>([\s\S]*?)</td>', r)
        wm = re.search(r'(\d{3})\([\+\-]?\d+\)', past.group(1)) if past else None
        if not wm:
            wm = re.search(r'(\d{3})\([\+\-]?\d+\)', r)
        info[hname] = {
            'lastRaceWeight': int(wm.group(1)) if wm else None,
            'father': father_m.group(1).strip() if father_m else None
        }
    return info

def fetch_post_training_weights(race_meta, horse_names):
    """JRA公式発表(木曜夕方〜金曜)の調教後馬体重ニュースから各馬の調教後馬体重を自動抽出"""
    weights = {}
    if not race_meta or not horse_names:
        return weights
    race_kw = race_meta['name'].replace('ステークス', '').replace('ジュベナイルフィリーズ', '').replace('フューチュリティ', '')[:5]
    headers = {'User-Agent': 'Mozilla/5.0'}
    for list_url, domain in [('https://www.sanspo.com/race/', 'https://www.sanspo.com'), ('https://www.nikkansports.com/keiba/', '')]:
        try:
            req = urllib.request.Request(list_url, headers=headers)
            html = urllib.request.urlopen(req, timeout=8).read().decode('utf-8', errors='replace')
            links = re.findall(r'<a[^>]*href="([^"]+)"[^>]*>([\s\S]{0,180}?)</a>', html)
            for href, txt in links:
                clean = re.sub(r'<[^>]+>', ' ', txt).strip()
                if race_kw in clean and '調教後馬体重' in clean:
                    full_u = (domain + href) if href.startswith('/') else href
                    art_html = urllib.request.urlopen(urllib.request.Request(full_u, headers=headers), timeout=8).read().decode('utf-8', errors='replace')
                    # Strip script/style/JSON-LD blocks before extracting body weights
                    body_html = re.sub(r'<(?:script|style)[^>]*>[\s\S]*?</(?:script|style)>', ' ', art_html)
                    plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', body_html))
                    for hn in horse_names:
                        m = re.search(re.escape(hn) + r'\s+\d+日(?:栗東|美浦|函館|札幌|小倉|新潟|福島|中京|京都|東京|阪神|中山)?\s*(\d{3})\s*(?:キロ|kg)', plain)
                        if not m:
                            m = re.search(re.escape(hn) + r'[^。\d]{0,18}(\d{3})\s*(?:キロ|kg)', plain)
                        if m:
                            weights[hn] = int(m.group(1))
                    if len(weights) >= 3:
                        return weights
        except Exception:
            continue
    return weights

def check_and_update_entries():
    """今後のレースの出馬表（出馬予定 ➔ 出走馬確定 ➔ 枠順確定・リアルタイムオッズ・確定馬体重）を自動検知して更新"""
    try:
        with open(ENTRIES_JSON, 'r', encoding='utf-8') as f:
            entries_data = json.load(f)
    except Exception:
        entries_data = {}

    try:
        with open(PRED_JSON, 'r', encoding='utf-8') as f:
            pred_data = json.load(f)
    except Exception:
        pred_data = {}

    try:
        with open(HORSE_JSON, 'r', encoding='utf-8') as f:
            horse_db = json.load(f)
    except Exception:
        horse_db = {}

    updated = False
    now = now_jst()
    finished_ids = get_finished_race_ids()

    for race in G1_SCHEDULE:
        r_id = race['id']
        race_dt = datetime.datetime.fromisoformat(race['date'])

        # 発走済み・結果確定済みのレースは出馬表再更新をスキップ（過去の予想データを保護）
        if str(r_id) in finished_ids or now >= race_dt:
            continue
        
        # 枠順・出馬表はレースの10日前〜発走直前まで監視
        days_until = (race_dt - now).total_seconds() / 86400
        
        if 0 <= days_until <= 10:
            log(f"Checking NetKeiba shutuba & odds for Race {r_id}: {race['name']}...")
            resolved_id, html = resolve_netkeiba_id(race)
            if html:
                starters, stage, odds_status, official_dt = parse_shutuba(html, resolved_id)
                if len(starters) >= 5:
                    if stage != 'gate_confirmed':
                        if days_until <= 3.5: # 木曜午後以降なら出走投票完了・出走馬確定
                            stage = 'starters_confirmed'
                        else:
                            stage = 'entry_scheduled'

                    odds_count = sum(1 for s in starters if s.get('odds'))
                    log(f"Found {len(starters)} starters for {race['name']} [Stage: {stage}, Odds: {odds_status} ({odds_count}/{len(starters)}), Updated: {official_dt}]!")
                    
                    # Refine jockey and stable names from HORSE_DATABASE if available
                    for s in starters:
                        hname = s['horseName']
                        if hname in KNOWN_STARTER_JOCKEYS:
                            s['jockey'] = KNOWN_STARTER_JOCKEYS[hname]
                        else:
                            s['jockey'] = clean_jockey_name(s.get('jockey'))
                        if hname in horse_db and horse_db[hname].get('stable'):
                            s['stable'] = horse_db[hname]['stable']

                    entries_data[r_id] = [
                        {
                            'waku': s['waku'],
                            'gate': s['gate'],
                            'horseName': s['horseName'],
                            'sexAge': s['sexAge'],
                            'load': s['load'],
                            'jockey': s['jockey'],
                            'stable': s['stable'],
                            'confirmedWeight': s.get('confirmedWeight'),
                            'weightDiff': s.get('weightDiff')
                        }
                        for s in starters
                    ]
                    
                    if 'races' in pred_data and r_id in pred_data['races']:
                        pred_data['races'][r_id]['entryStatus'] = stage
                        pred_data['races'][r_id]['oddsStatus'] = odds_status
                        if official_dt:
                            pred_data['races'][r_id]['oddsUpdatedAt'] = official_dt
                        else:
                            pred_data['races'][r_id]['oddsUpdatedAt'] = now.strftime('%Y-%m-%d %H:%M:%S')
                        pred_starters = pred_data['races'][r_id].get('starters', [])
                        
                        # Filter to only actual runners
                        existing_map = {p['horseName']: p for p in pred_starters}
                        past_info_map = fetch_shutuba_past_info(resolved_id)
                        post_train_weights = fetch_post_training_weights(race, [s['horseName'] for s in starters])
                        
                        new_pred_starters = []
                        for s in starters:
                            hname = s['horseName']
                            p_meta = past_info_map.get(hname, {})
                            if hname in existing_map:
                                ps = dict(existing_map[hname])
                                ps['gate'] = s['gate']
                                ps['waku'] = s['waku']
                                ps['jockey'] = s['jockey']
                                ps['stable'] = s['stable']
                                ps['sexAge'] = s['sexAge']
                                ps['load'] = s['load']
                                if p_meta.get('lastRaceWeight'):
                                    ps['lastRaceWeight'] = p_meta['lastRaceWeight']
                                if p_meta.get('father') and not ps.get('father'):
                                    ps['father'] = p_meta['father']
                                if hname in post_train_weights:
                                    ps['trainingWeight'] = post_train_weights[hname]
                                elif ps.get('trainingWeight') == 490 and r_id != '19':
                                    # 未発表段階の旧プレースホルダ490kgを除去し、実発表までは前走馬体重を表示
                                    ps.pop('trainingWeight', None)
                                if s.get('odds'):
                                    if odds_status == 'estimated':
                                        ps['estimatedOdds'] = s['odds']
                                    elif not ps.get('estimatedOdds') and ps.get('odds'):
                                        ps['estimatedOdds'] = ps['odds']
                                    ps['odds'] = s['odds']
                                if s.get('placeOdds'):
                                    ps['placeOdds'] = s['placeOdds']
                                if s.get('pop'):
                                    if odds_status == 'estimated':
                                        ps['estimatedPop'] = s['pop']
                                    elif not ps.get('estimatedPop') and ps.get('pop'):
                                        ps['estimatedPop'] = ps['pop']
                                    ps['pop'] = s['pop']
                                if s.get('confirmedWeight'):
                                    if ps.get('confirmedWeight') != s['confirmedWeight']:
                                        log(f"⚡ Confirmed weight detected for {hname}: {s['confirmedWeight']}kg ({s.get('weightDiff')})")
                                    ps['confirmedWeight'] = s['confirmedWeight']
                                    ps['weightDiff'] = s.get('weightDiff')
                                if not ps.get('concerns'):
                                    ps['concerns'] = HORSE_CONCERNS_DATABASE.get(hname, horse_db.get(hname, {}).get('concerns', ''))
                                new_pred_starters.append(ps)
                            else:
                                if p_meta.get('lastRaceWeight'):
                                    s['lastRaceWeight'] = p_meta['lastRaceWeight']
                                if p_meta.get('father'):
                                    s['father'] = p_meta['father']
                                if hname in post_train_weights:
                                    s['trainingWeight'] = post_train_weights[hname]
                                if s.get('odds') and odds_status == 'estimated':
                                    s['estimatedOdds'] = s['odds']
                                if s.get('pop') and odds_status == 'estimated':
                                    s['estimatedPop'] = s['pop']
                                if not s.get('concerns'):
                                    s['concerns'] = HORSE_CONCERNS_DATABASE.get(hname, horse_db.get(hname, {}).get('concerns', ''))
                                new_pred_starters.append(s)

                        # Re-calculate sequential popularity for estimated odds if pop missing
                        def safe_odds(val):
                            try:
                                return float(val) if val is not None else 999.0
                            except (ValueError, TypeError):
                                return 999.0

                        if any(item.get('odds') and not item.get('pop') for item in new_pred_starters):
                            sorted_by_odds = sorted(new_pred_starters, key=lambda x: safe_odds(x.get('odds')))
                            for idx, item in enumerate(sorted_by_odds):
                                item['pop'] = idx + 1

                        if stage == 'gate_confirmed':
                            pred_data['races'][r_id]['starters'] = sorted(new_pred_starters, key=lambda x: (x.get('gate') or 99))
                        else:
                            pred_data['races'][r_id]['starters'] = sorted(new_pred_starters, key=lambda x: x['horseName'])

                        # Enrich 1-week/final workouts & trainer/jockey camp comments from vetted DB & live news
                        wc_count = enrich_race_workouts_and_camp(r_id, race, pred_data['races'][r_id]['starters'], horse_db)
                        if wc_count:
                            log(f"Enriched 1-week/final workouts & camp comments for Race {r_id} ({wc_count} horses)")

                        # Recalculate Contender Ranking whenever starters, gates, weights, workouts or camp comments are updated
                        new_ranking = compute_contender_ranking(r_id, pred_data['races'][r_id]['starters'], horse_db, race)
                        pred_data['races'][r_id]['contenderRanking'] = new_ranking

                        # If this race is activeRaceId, also sync top-level
                        active_id = str(pred_data.get('activeRaceId', '19'))
                        if r_id == active_id:
                            pred_data['starters'] = pred_data['races'][r_id]['starters']
                            pred_data['entryStatus'] = stage
                            pred_data['oddsStatus'] = odds_status
                            pred_data['oddsUpdatedAt'] = pred_data['races'][r_id]['oddsUpdatedAt']
                            pred_data['contenderRanking'] = new_ranking

                        log(f"Auto-recalculated contender ranking for Race {r_id} ({race['name']}) [Starters: {len(new_ranking)}]")

                    updated = True

    if updated:
        with open(ENTRIES_JSON, 'w', encoding='utf-8') as f:
            json.dump(entries_data, f, ensure_ascii=False, indent=2)
        with open(os.path.join(APP_DIR, 'src', 'entries_data.js'), 'w', encoding='utf-8') as f:
            f.write('export const ENTRIES_DATA = ' + json.dumps(entries_data, ensure_ascii=False, indent=2) + ';\n')

        with open(PRED_JSON, 'w', encoding='utf-8') as f:
            json.dump(pred_data, f, ensure_ascii=False, indent=2)
        with open(os.path.join(APP_DIR, 'src', 'prediction_data.js'), 'w', encoding='utf-8') as f:
            f.write('export const PREDICTION_DATA = ' + json.dumps(pred_data, ensure_ascii=False, indent=2) + ';\n')

        log("Updated entries_data and prediction_data successfully.")
        return True
    else:
        log("No new entries updates required at this time.")
        return False

def parse_netkeiba_result(html, race_meta, existing_pred_race=None, horse_db=None):
    """NetKeiba結果ページ (result.html) から着順・タイム・騎手・オッズ・払戻金・天気馬場・ラップ・コーナー通過順を完全抽出"""
    if not html or 'HorseList' not in html:
        return None

    horse_db = horse_db or {}
    pred_starters_map = {}
    if existing_pred_race and existing_pred_race.get('starters'):
        for ps in existing_pred_race['starters']:
            pred_starters_map[ps.get('horseName')] = ps

    # 1. Weather & Track Condition
    weather = '晴'
    w_m = re.search(r'class=\"Icon_Weather[^\"]*\"[^>]*(?:title|aria-label)=\"([^\"]+)\"', html)
    if w_m:
        weather = w_m.group(1).strip()

    track_condition = '良'
    tc_m = re.search(r'<span class=\"Item03\">\s*([^<\s]+)\s*</span>', html)
    if tc_m:
        track_condition = tc_m.group(1).strip()

    # 2. Finishing Results Rows
    rows = re.findall(r'<tr[^>]*class=\"HorseList[^\"]*\"[^>]*>([\s\S]*?)</tr>', html)
    results_list = []
    for row in rows:
        rank_m = re.search(r'<div class=\"Rank\">([^<]+)</div>', row)
        gate_m = re.search(r'<td class=\"Num Txt_C\">\s*<div>(\d+)</div>', row)
        name_m = re.search(r'<span class=\"HorseNameSpan\">([^<]+)</span>', row)
        if not name_m:
            name_m = re.search(r'Horse_?Name[\s\S]*?<a[^>]*title=\"([^\"]+)\"', row)
        sex_m = re.search(r'<span class=\"Lgt_Txt[^\"]*\">\s*([^\s<]+)', row)
        load_m = re.search(r'<span class=\"JockeyWeight\">([\d\.]+)</span>', row)
        jockey_title_m = re.search(r'<td class=\"Jockey\"[^>]*>[\s\S]*?<a[^>]*title=\"([^\"]+)\"', row)
        jockey_span_m = re.search(r'<span class=\"JockeyNameSpan\">\s*([^<\s]+)', row)
        times = re.findall(r'<span class=\"RaceTime\">([^<]*)</span>', row)
        pop_m = re.search(r'<span class=\"OddsPeople\">(\d+)</span>', row)
        odds_m = re.search(r'<td class=\"Odds Txt_R\"[^>]*>\s*<span[^>]*>([\d\.]+)</span>', row)
        # Last 3F sits right after Odds Txt_R
        l3f_m = re.search(r'<td class=\"Odds Txt_R\"[\s\S]*?</td>\s*<td class=\"Time[^\"]*\"[^>]*>\s*([\d\.]+)\s*</td>', row)
        pass_m = re.search(r'<td class=\"PassageRate\">\s*([^<\s]+)', row)
        tr_loc_m = re.search(r'<td class=\"Trainer\">[\s\S]*?<span[^>]*>([^<]+)</span>', row)
        tr_name_m = re.search(r'<span class=\"TrainerNameSpan\">\s*([^<\s]+)', row)
        wt_m = re.search(r'<td class=\"Weight\">\s*([\s\S]*?)</td>', row)

        if not name_m or not rank_m:
            continue

        hname = name_m.group(1).strip()
        r_txt = rank_m.group(1).strip()
        rank = int(r_txt) if r_txt.isdigit() else r_txt
        gate = int(gate_m.group(1)) if gate_m else 0

        ps = pred_starters_map.get(hname, {})
        h_db = horse_db.get(hname, {})

        sex_age = sex_m.group(1).strip() if sex_m else (ps.get('sexAge') or '牡4')
        try:
            load_v = float(load_m.group(1)) if load_m else float(ps.get('load') or 58)
            if load_v.is_integer():
                load_v = int(load_v)
        except Exception:
            load_v = 58

        raw_jockey = jockey_title_m.group(1).strip() if jockey_title_m else (jockey_span_m.group(1).strip() if jockey_span_m else '')
        jockey = KNOWN_STARTER_JOCKEYS.get(hname) or ps.get('jockey') or clean_jockey_name(raw_jockey)

        time_s = times[0].strip() if len(times) > 0 and times[0].strip() else '-'
        margin_s = times[1].strip() if len(times) > 1 and times[1].strip() else '-'
        passing_s = pass_m.group(1).strip() if pass_m else '-'
        l3f_s = l3f_m.group(1).strip() if l3f_m else '-'
        odds_s = odds_m.group(1).strip() if odds_m else (ps.get('odds') or '-')
        pop_v = int(pop_m.group(1)) if pop_m else (ps.get('pop') or 99)

        wt_raw = re.sub(r'<[^>]+>', '', wt_m.group(1)).strip() if wt_m else ''
        wm = re.match(r'(\d{3})\s*(?:\(([^)]+)\))?', wt_raw)
        wt_s = wm.group(1) if wm else '-'
        diff_s = wm.group(2).strip() if (wm and wm.group(2)) else '-'

        if ps.get('stable'):
            stable_s = ps['stable']
        elif h_db.get('stable'):
            stable_s = h_db['stable']
        else:
            loc_s = tr_loc_m.group(1).strip() if tr_loc_m else ''
            tr_s = tr_name_m.group(1).strip() if tr_name_m else ''
            stable_s = f"{tr_s} ({loc_s})" if loc_s else tr_s

        results_list.append([
            rank, gate, hname, sex_age, load_v, jockey,
            time_s, margin_s, passing_s, l3f_s, odds_s, pop_v,
            wt_s, diff_s, stable_s
        ])

    # 着順1〜3着が揃っていなければまだ確定前と判定
    numeric_ranks = [r[0] for r in results_list if isinstance(r[0], int)]
    if len(results_list) < 5 or 1 not in numeric_ranks or 2 not in numeric_ranks or 3 not in numeric_ranks:
        return None

    # 3. Payouts Table
    payouts_list = []
    pay_tables = re.findall(r'<table[^>]*class=\"Payout_Detail_Table\"[^>]*>([\s\S]*?)</table>', html)
    for pt in pay_tables:
        trs = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', pt)
        for tr in trs:
            th = re.search(r'<th>([^<]+)</th>', tr)
            if not th:
                continue
            ptype = th.group(1).strip().replace('3連複', '三連複').replace('3連単', '三連単')
            res_td = re.search(r'<td class=\"Result\">([\s\S]*?)</td>', tr)
            pay_td = re.search(r'<td class=\"Payout\">([\s\S]*?)</td>', tr)
            pop_td = re.search(r'<td class=\"Ninki\">([\s\S]*?)</td>', tr)
            if not (res_td and pay_td and pop_td):
                continue

            rhtml = res_td.group(1)
            if '<ul>' in rhtml:
                uls = re.findall(r'<ul>([\s\S]*?)</ul>', rhtml)
                sep = '→' if ptype in ('馬単', '三連単') else '-'
                combs = []
                for ul in uls:
                    nums = [s.strip() for s in re.findall(r'<span>([^<]+)</span>', ul) if s.strip()]
                    if nums:
                        combs.append(sep.join(nums))
                comb_str = '<br>'.join(combs)
            else:
                divs = re.findall(r'<div><span>([^<]*)</span></div>', rhtml)
                nums = [d.strip() for d in divs if d.strip()]
                comb_str = '<br>'.join(nums)

            pay_raw = re.sub(r'<br\s*/?>', '\n', pay_td.group(1))
            pay_raw = re.sub(r'<[^>]+>', '', pay_raw).strip()
            vals = ['¥' + v.replace('円', '').strip() for v in pay_raw.splitlines() if v.strip()]
            val_str = '<br>'.join(vals)

            pops = [p.replace('人気', '').strip() for p in re.findall(r'<span>([^<]+)</span>', pop_td.group(1)) if p.strip()]
            pop_str = '<br>'.join(pops)

            payouts_list.append({
                'type': ptype,
                'comb': comb_str,
                'val': val_str,
                'pop': pop_str
            })

    # 単勝払戻金が出ていなければまだ配当確定前
    if not any(p['type'] == '単勝' and p['val'] for p in payouts_list):
        return None

    # 4. Pace & Laps
    pace_code_m = re.search(r'class=\"RapPace_Title\"[^>]*>[\s\S]*?<span>([^<]+)</span>', html)
    pace_code = pace_code_m.group(1).strip() if pace_code_m else 'M'
    pace_label = {'H': 'ハイペース', 'S': 'スローペース'}.get(pace_code, '平均ペース (ミドル)')

    def parse_sec(val):
        if ':' in val:
            parts = val.split(':')
            return float(parts[0]) * 60.0 + float(parts[1])
        return float(val)

    lap_times = []
    lap_m = re.search(r'<table[^>]*Race_HaronTime[^>]*>([\s\S]*?)</table>', html)
    if lap_m:
        # 区間ラップ（すべて20秒前後の値）を優先し、無ければ累積行を使用
        lap_trs = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', lap_m.group(1))
        for ltr in lap_trs:
            cells = [re.sub(r'<[^>]+>', '', c).strip() for c in re.findall(r'<td[^>]*>([\s\S]*?)</td>', ltr)]
            if cells and all(re.match(r'^(?:\d+:)?[\d\.]+$', c) for c in cells[:5]):
                vals = [parse_sec(c) for c in cells]
                if not lap_times or (len(vals) >= 2 and vals[1] < 20.0):
                    lap_times = vals
                    if vals[1] < 20.0:
                        break

    front_1000m = '-'
    back_1000m = '-'
    lap_str_list = [f"{v:.1f}" for v in lap_times] if lap_times and len(lap_times) >= 2 and lap_times[1] < 20.0 else []
    if len(lap_times) >= 5:
        if lap_times[1] < 20.0:
            front_1000m = f"{sum(lap_times[:5]):.1f}"
            if len(lap_times) >= 10:
                back_1000m = f"{sum(lap_times[-5:]):.1f}"
            elif len(lap_times) >= 3:
                back_1000m = f"{sum(lap_times[-3:]):.1f}"
        else:
            front_1000m = f"{lap_times[4]:.1f}"

    return {
        'results': results_list,
        'payouts': payouts_list,
        'weather': weather,
        'trackCondition': track_condition,
        'paceLabel': pace_label,
        'front1000m': front_1000m,
        'back1000m': back_1000m,
        'lapTimes': lap_str_list,
    }

def build_race_review(race_meta, parsed_res, existing_pred_race=None):
    """確定した着順・払戻・ラップ・戦前評価からレース回顧データを自動生成（UI完全準拠スキーマ）"""
    r_id = str(race_meta['id'])
    results_list = parsed_res['results']
    w_row = results_list[0]
    s_row = results_list[1]
    t_row = results_list[2]

    race_num_map = {
        '19': '第46回 ジャパンカップ',
        '20': '第27回 チャンピオンズカップ',
        '21': '第78回 阪神ジュベナイルフィリーズ',
        '22': '第78回 朝日杯フューチュリティステークス',
        '23': '第43回 ホープフルステークス',
        '24': '第71回 有馬記念',
    }
    full_name = race_num_map.get(r_id, race_meta['name'])
    date_str = race_meta['date'][:10]

    # Pre-race contender lookup for enriched comments
    pred_map = {}
    if existing_pred_race and existing_pred_race.get('starters'):
        for ps in existing_pred_race['starters']:
            pred_map[ps.get('horseName')] = ps

    # Analyze passing order of winner
    corner_parts = [p for p in str(w_row[8]).split('-') if p.isdigit()]
    last_corner_pos = int(corner_parts[-1]) if corner_parts else 5
    style_desc = '先行抜け出し' if last_corner_pos <= 4 else ('中団待機からの正攻法' if last_corner_pos <= 9 else '後方一気の末脚勝負')

    summary = (
        f"{race_meta['location']}・{race_meta['course']}（馬場:{parsed_res['trackCondition']}・天候:{parsed_res['weather']}）で行われた{full_name}。"
        f"{w_row[11]}番人気の{w_row[2]}（{w_row[5]}騎手）が{style_desc}から上がり3F {w_row[9]}秒の脚で突き抜け、勝ちタイム{w_row[6]}で快勝した。"
        f"2着には{s_row[7]}馬身差で{s_row[11]}番人気{s_row[2]}（{s_row[5]}騎手）、3着には{t_row[11]}番人気{t_row[2]}（{t_row[5]}騎手）が入線した。"
    )

    # Track bias & position insight
    top3_gates = [w_row[1], s_row[1], t_row[1]]
    avg_gate = sum(top3_gates) / 3.0
    gate_bias = (
        '内枠・経済コースを通った馬が優勢な立ち回り決着。'
        if avg_gate <= 6
        else ('中〜外枠からの伸びが目立つフラット〜外差し有利なトラックバイアス。' if avg_gate >= 11 else '内外の極端な有利不利が少なく、地力と決め手がストレートに問われた公正な馬場状態。')
    )

    # Compute agari ranking across all runners
    agari_vals = []
    for r in results_list:
        if re.match(r'^[\d\.]+$', str(r[9])):
            agari_vals.append(float(r[9]))
    sorted_agari = sorted(agari_vals)

    horse_reviews = []
    for r in results_list:
        hname = r[2]
        rk = r[0]
        ps = pred_map.get(hname, {})
        c_pos = r[8]
        is_good = isinstance(rk, int) and rk <= 3
        a_rank = None
        if re.match(r'^[\d\.]+$', str(r[9])):
            a_rank = sorted_agari.index(float(r[9])) + 1

        if rk == 1:
            factor_txt = f"【勝因】{c_pos}の位置取りから上がり{r[9]}秒の鋭い末脚を発揮し、{w_row[6]}で完勝。"
            review_txt = f"{c_pos}の中団からスムーズに折り合い、直線で力強く抜け出して優勝。{ps.get('strengths', '')}".strip()
            next_cond = "次走の国内外王道G1でも中心的存在。"
        elif is_good:
            factor_txt = f"【好走要因】{c_pos}から上がり{r[9]}秒（{a_rank or '-'}位）の脚を使い{rk}着に粘り込み・強襲。"
            review_txt = f"{c_pos}から上がり{r[9]}秒の決め手を繰り出し{rk}着（勝ち馬と{r[7]}差）。能力の高さを改めて証明。"
            next_cond = "次戦でも同距離・同格G1で勝ち負け必至。"
        else:
            concern_note = ps.get('concerns', '')
            factor_txt = f"道中{c_pos}から上がり{r[9]}秒で{rk}着（{r[7] if r[7] != '-' else ''}差）。{concern_note}".strip()
            review_txt = factor_txt
            next_cond = "条件替わりや展開・枠順の噛み合いがあれば巻き返し可能。"

        horse_reviews.append({
            'rank': rk,
            'sortRank': rk if isinstance(rk, int) else 99,
            'gate': r[1],
            'name': hname,
            'sexAge': r[3],
            'load': r[4],
            'jockey': r[5],
            'time': r[6],
            'margin': r[7],
            'passing': c_pos,
            'agari': r[9],
            'agariRank': a_rank,
            'pop': r[11],
            'odds': r[10],
            'stable': r[14],
            'type': 'good' if is_good else 'poor',
            'factor': factor_txt[:140],
            'review': review_txt,
            'nextCondition': next_cond,
        })

    target_horses = []
    for idx, row in enumerate([w_row, s_row, t_row]):
        rk_label = f"{idx + 1}着"
        target_horses.append({
            'gate': row[1],
            'name': row[2],
            'finishRank': rk_label,
            'tag': 'G1制覇・王道主役' if idx == 0 else ('G1好走・地力証明' if idx == 1 else '上位健闘・次戦注目'),
            'badgeType': 'pickup',
            'reason': f"通過順{row[8]}から上がり{row[9]}秒で{rk_label}入線。{row[10]}倍({row[11]}番人気)の評価に応える高いパフォーマンス。",
            'nextTargetCondition': f"{race_meta['location']}・同等距離または次期王道G1戦線。",
            'recommendedRace': '次走主要G1 / 有馬記念戦線',
        })

    return {
        'raceId': r_id,
        'raceName': full_name,
        'englishName': race_meta.get('englishName', race_meta['name']),
        'date': date_str,
        'venue': race_meta['location'],
        'course': race_meta['course'],
        'weather': parsed_res['weather'],
        'trackCondition': parsed_res['trackCondition'],
        'cushionValue': existing_pred_race.get('cushionValue', '-') if existing_pred_race else '-',
        'winningTime': w_row[6],
        'winner': {
            'name': w_row[2],
            'gate': w_row[1],
            'jockey': w_row[5],
            'pop': w_row[11],
            'odds': w_row[10],
        },
        'summary': summary,
        'raceLevel': {
            'rating': 5,
            'label': 'S級（公式結果確定・即時解析）',
            'comment': f"勝ち時計{w_row[6]}（{parsed_res['paceLabel']}）。上位馬の完成度・パフォーマンスともG1に相応しいハイレベルな一戦。"
        },
        'pace': {
            'front1000m': parsed_res['front1000m'],
            'back1000m': parsed_res['back1000m'],
            'paceType': parsed_res['paceLabel'],
            'lapTimes': parsed_res['lapTimes'],
            'comment': f"{parsed_res['paceLabel']}で推移。勝ち馬{w_row[2]}は{w_row[8]}の隊列から上がり{w_row[9]}秒の脚を使って押し切り・差し切りを決めた。"
        },
        'trackBias': {
            'courseCondition': f"{race_meta['location']}{race_meta['course']}（天候:{parsed_res['weather']} / 馬場:{parsed_res['trackCondition']}）。",
            'advantage': f"{gate_bias} 3着内馬番は{top3_gates[0]}-{top3_gates[1]}-{top3_gates[2]}（4角通過 {w_row[8]} / {s_row[8]} / {t_row[8]}）。"
        },
        'nextRaceInsights': {
            'targetHorses': target_horses,
            'pedigreeInsights': f"勝ち馬{w_row[2]}の持続力と上がり{w_row[9]}秒の瞬発力が噛み合った決着。"
        },
        'horseReviews': horse_reviews,
    }

def check_and_update_finished_races(now=None):
    """発走時刻を経過したG1レースの公式結果・払戻金・回顧レビューをNetKeibaから自動取得して即時反映"""
    now = now or now_jst()
    log("Checking for concluded G1 races to finalize results, payouts and race reviews...")

    try:
        with open(REVIEWS_JSON, 'r', encoding='utf-8') as f:
            reviews_data = json.load(f)
    except Exception:
        reviews_data = {}

    try:
        with open(PAYOUTS_JSON, 'r', encoding='utf-8') as f:
            payouts_data = json.load(f)
    except Exception:
        payouts_data = {}

    try:
        with open(RESULTS_JSON, 'r', encoding='utf-8') as f:
            results_data = json.load(f)
    except Exception:
        results_data = {}

    try:
        with open(PRED_JSON, 'r', encoding='utf-8') as f:
            pred_data = json.load(f)
    except Exception:
        pred_data = {}

    try:
        with open(HORSE_JSON, 'r', encoding='utf-8') as f:
            horse_db = json.load(f)
    except Exception:
        horse_db = {}

    updated = False

    for race in G1_SCHEDULE:
        r_id = race['id']
        race_dt = datetime.datetime.fromisoformat(race['date'])

        # 発走時刻を経過しているか確認（JST基準）
        if now >= race_dt:
            needs_update = (r_id not in reviews_data or r_id not in payouts_data or r_id not in results_data)
            if needs_update:
                log(f"Race {r_id} ({race['name']}) past post time ({race['date']} JST)! Fetching official results from NetKeiba...")
                resolved_id, _ = resolve_netkeiba_id(race)
                url = f"https://race.netkeiba.com/race/result.html?race_id={resolved_id}"
                html = fetch_html(url)
                existing_pred_race = pred_data.get('races', {}).get(r_id)
                parsed_res = parse_netkeiba_result(html, race, existing_pred_race, horse_db)

                if parsed_res:
                    results_data[r_id] = parsed_res['results']
                    payouts_data[r_id] = parsed_res['payouts']
                    reviews_data[r_id] = build_race_review(race, parsed_res, existing_pred_race)

                    if existing_pred_race is not None:
                        existing_pred_race['status'] = 'finished'
                        existing_pred_race['oddsStatus'] = 'final'
                        # Sync final result odds & confirmed weights back onto pre-race starters snapshot
                        res_by_name = {row[2]: row for row in parsed_res['results']}
                        for s in existing_pred_race.get('starters', []):
                            r_row = res_by_name.get(s.get('horseName'))
                            if r_row:
                                if r_row[10] != '-':
                                    s['odds'] = r_row[10]
                                if isinstance(r_row[11], int) and r_row[11] < 99:
                                    s['pop'] = r_row[11]
                                if r_row[12] != '-' and r_row[12].isdigit():
                                    s['confirmedWeight'] = int(r_row[12])
                                    if r_row[13] != '-':
                                        s['weightDiff'] = r_row[13]

                    w = parsed_res['results'][0]
                    log(f"🏆 Finalized Race {r_id} ({race['name']}): 1着 {w[1]}番 {w[2]} ({w[5]}, {w[6]}, {w[10]}倍) [{len(parsed_res['results'])} runners, {len(parsed_res['payouts'])} payouts]")
                    updated = True
                else:
                    log(f"⏳ Official results/payouts for Race {r_id} ({race['name']}) not yet finalized on NetKeiba; will retry next cycle.")

    # Check next upcoming race for activeRaceId (JST基準)
    upcoming = [r for r in G1_SCHEDULE if datetime.datetime.fromisoformat(r['date']) > now]
    if upcoming:
        next_race_id = upcoming[0]['id']
        if pred_data.get('activeRaceId') != next_race_id and next_race_id in pred_data.get('races', {}):
            log(f"Advancing prediction activeRaceId to next upcoming G1: {next_race_id} ({upcoming[0]['name']}).")
            pred_data['activeRaceId'] = next_race_id
            if 'starters' in pred_data['races'][next_race_id]:
                pred_data['starters'] = pred_data['races'][next_race_id]['starters']
            if 'contenderRanking' in pred_data['races'][next_race_id]:
                pred_data['contenderRanking'] = pred_data['races'][next_race_id]['contenderRanking']
            updated = True

    if updated:
        with open(REVIEWS_JSON, 'w', encoding='utf-8') as f:
            json.dump(reviews_data, f, ensure_ascii=False, indent=2)
        with open(os.path.join(APP_DIR, 'src', 'race_reviews_data.js'), 'w', encoding='utf-8') as f:
            f.write('export const RACE_REVIEWS_DATA = ' + json.dumps(reviews_data, ensure_ascii=False, indent=2) + ';\n')

        with open(PAYOUTS_JSON, 'w', encoding='utf-8') as f:
            json.dump(payouts_data, f, ensure_ascii=False, indent=2)
        with open(os.path.join(APP_DIR, 'src', 'payouts_data.js'), 'w', encoding='utf-8') as f:
            f.write('export const PAYOUTS_DATA = ' + json.dumps(payouts_data, ensure_ascii=False, indent=2) + ';\n')

        with open(RESULTS_JSON, 'w', encoding='utf-8') as f:
            json.dump(results_data, f, ensure_ascii=False, indent=2)

        with open(PRED_JSON, 'w', encoding='utf-8') as f:
            json.dump(pred_data, f, ensure_ascii=False, indent=2)
        with open(os.path.join(APP_DIR, 'src', 'prediction_data.js'), 'w', encoding='utf-8') as f:
            f.write('export const PREDICTION_DATA = ' + json.dumps(pred_data, ensure_ascii=False, indent=2) + ';\n')

        log("Successfully synchronized post-race results, payouts, and reviews.")
        return True
    else:
        log("No finished race updates required at this time.")
        return False

def mirror_public_data():
    """ブラウザがリロード不要で最新JSONを取得できるよう public/data/ に全データJSONをミラーリング"""
    os.makedirs(PUBLIC_DATA_DIR, exist_ok=True)
    copies = [
        (PRED_JSON, 'prediction_data.json'),
        (ENTRIES_JSON, 'entries_data.json'),
        (PAYOUTS_JSON, 'payouts_data.json'),
        (REVIEWS_JSON, 'race_reviews_data.json'),
        (RESULTS_JSON, 'results_data.json'),
    ]
    for src_path, dst_name in copies:
        if os.path.exists(src_path):
            with open(src_path, 'r', encoding='utf-8') as rf:
                content = rf.read()
            with open(os.path.join(PUBLIC_DATA_DIR, dst_name), 'w', encoding='utf-8') as wf:
                wf.write(content)
    log(f"Mirrored {len(copies)} JSON feeds to public/data/.")

def sync_all():
    """public/data、index.html、src/main.jsを同期し、Viteでビルドして変更があればGitへコミット＆プッシュ"""
    log("Running master synchronization across the codebase...")
    mirror_public_data()

    gen_script = os.path.join(APP_DIR, 'scripts', 'build_clean_v11.py')
    if os.path.exists(gen_script):
        subprocess.run([sys.executable, gen_script], cwd=APP_DIR, check=True)
    
    log("Running Vite production build (npm run build)...")
    res = subprocess.run(['npm', 'run', 'build'], cwd=APP_DIR, capture_output=True, text=True)
    if res.returncode == 0:
        log("Vite build succeeded!")
    else:
        log(f"Vite build error: {res.stderr}")
        return

    # Check if there are actual tracked/untracked changes before committing
    st_res = subprocess.run(['git', 'status', '--porcelain'], cwd=APP_DIR, capture_output=True, text=True)
    changed_files = [line for line in st_res.stdout.splitlines() if not line.endswith('scripts/update.log')]
    if not changed_files:
        log("No meaningful repository diff detected; skipping redundant commit/push.")
        return

    # Git commit & push
    log("Pushing updates to GitHub...")
    subprocess.run(['git', 'add', '.'], cwd=APP_DIR)
    commit_res = subprocess.run(['git', 'commit', '-m', 'chore(auto-update): sync confirmed starters, odds & race status [skip ci]'], cwd=APP_DIR, capture_output=True, text=True)
    log(f"Git commit: {commit_res.stdout.strip() or commit_res.stderr.strip()}")
    
    push_res = subprocess.run(['git', 'push', 'origin', 'main'], cwd=APP_DIR, capture_output=True, text=True)
    if push_res.returncode == 0:
        log("Git push succeeded! Remote repository is fully updated.")
    else:
        log(f"Git push note/result: {push_res.stderr.strip() or push_res.stdout.strip()}")

    log("Publishing dist to gh-pages branch...")
    subprocess.run(['npx', '--yes', 'gh-pages', '-d', 'dist'], cwd=APP_DIR)
    log("GitHub Pages deployment published!")

def main():
    log("GRAND STABLE Auto-Update System initialized.")
    if len(sys.argv) > 1 and sys.argv[1] in ['--recalc-rankings', '--update-rankings']:
        log("Recalculating contender rankings across all upcoming G1 races...")
        try:
            with open(PRED_JSON, 'r', encoding='utf-8') as f:
                pred_data = json.load(f)
            with open(HORSE_JSON, 'r', encoding='utf-8') as f:
                horse_db = json.load(f)
            if update_all_contender_rankings(pred_data, horse_db):
                with open(PRED_JSON, 'w', encoding='utf-8') as f:
                    json.dump(pred_data, f, ensure_ascii=False, indent=2)
                with open(os.path.join(APP_DIR, 'src', 'prediction_data.js'), 'w', encoding='utf-8') as f:
                    f.write('export const PREDICTION_DATA = ' + json.dumps(pred_data, ensure_ascii=False, indent=2) + ';\n')
                log("Successfully recalculated contender rankings.")
                sync_all()
        except Exception as e:
            log(f"Error recalculating rankings: {e}")
        return

    if len(sys.argv) > 1 and sys.argv[1] == '--daemon':
        log("Daemon mode started. Checking every 15 minutes...")
        while True:
            try:
                has_entries = check_and_update_entries()
                has_finished = check_and_update_finished_races()
                if has_entries or has_finished:
                    sync_all()
            except Exception as e:
                log(f"Unexpected error in daemon loop: {e}")
            time.sleep(900)
    else:
        # One-shot check & sync
        has_entries = check_and_update_entries()
        has_finished = check_and_update_finished_races()
        # Ensure rankings are freshly calculated from current starters & factors
        try:
            with open(PRED_JSON, 'r', encoding='utf-8') as f:
                pred_data = json.load(f)
            with open(HORSE_JSON, 'r', encoding='utf-8') as f:
                horse_db = json.load(f)
            if update_all_contender_rankings(pred_data, horse_db):
                with open(PRED_JSON, 'w', encoding='utf-8') as f:
                    json.dump(pred_data, f, ensure_ascii=False, indent=2)
                with open(os.path.join(APP_DIR, 'src', 'prediction_data.js'), 'w', encoding='utf-8') as f:
                    f.write('export const PREDICTION_DATA = ' + json.dumps(pred_data, ensure_ascii=False, indent=2) + ';\n')
        except Exception as e:
            log(f"Note during ranking update: {e}")
        sync_all()
        log("One-shot check completed.")

if __name__ == '__main__':
    main()
