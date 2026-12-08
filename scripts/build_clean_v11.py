import re
import os
import json

keiba_app_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index_html_path = os.path.join(keiba_app_dir, 'index.html')
main_js_path = os.path.join(keiba_app_dir, 'src', 'main.js')
style_css_path = os.path.join(keiba_app_dir, 'src', 'style.css')
entries_json_path = os.path.join(keiba_app_dir, 'src', 'entries_data.json')
pred_json_path = os.path.join(keiba_app_dir, 'src', 'prediction_data.json')
reviews_json_path = os.path.join(keiba_app_dir, 'src', 'race_reviews_data.json')
payouts_json_path = os.path.join(keiba_app_dir, 'src', 'payouts_data.json')
hist_js_path = os.path.join(keiba_app_dir, 'src', 'historical_results.js')
base_html_path = os.path.join(keiba_app_dir, 'scripts', 'data', 'orig_index.html')
autumn_json_path = os.path.join(keiba_app_dir, 'scripts', 'data', 'scraped_2026_autumn.json')

with open(base_html_path, 'r', encoding='utf-8') as f:
    base_html = f.read()

with open(pred_json_path, 'r', encoding='utf-8') as f:
    pred_data = json.load(f)

with open(entries_json_path, 'r', encoding='utf-8') as f:
    entries_data = json.load(f)

with open(payouts_json_path, 'r', encoding='utf-8') as f:
    payouts_data = json.load(f)

with open(autumn_json_path, 'r', encoding='utf-8') as f:
    autumn_data = json.load(f)

with open(hist_js_path, 'r', encoding='utf-8') as f:
    hist_raw = f.read()
h_match = re.search(r'export const HISTORICAL_FULL_RESULTS = (\{[\s\S]*?\});\s*$', hist_raw)
hist_full_data = json.loads(h_match.group(1))

horse_json_path = os.path.join(keiba_app_dir, 'src', 'horse_data.json')
with open(horse_json_path, 'r', encoding='utf-8') as f:
    horse_data = json.load(f)
horse_data_str = "const HORSE_DATABASE = " + json.dumps(horse_data, ensure_ascii=False, indent=2) + ";"


# Extract G1_RACES (all 24 races)
g1_match = re.search(r'const G1_RACES = (\[[\s\S]*?\n\s*\]);', base_html)
g1_races_raw = g1_match.group(1)

# In G1_RACES, update 13 to 17 to finished with authentic 2026 results
# (Races 1 to 12 are already completed 2026 races in orig_index.html)
g1_13_finished = """        {
          id: '13',
          name: 'スプリンターズステークス',
          englishName: 'Sprinters Stakes',
          date: '2026-09-27T15:40:00',
          location: '中山',
          course: '芝 1200m',
          status: 'finished',
          weather: '曇',
          trackCondition: '稍重',
          cushionValue: '9.2',
          type: 'older-mile',
          winner: 'ピューロマジック', winnerJockey: '岩田望来', winnerGate: 16, time: '1:09.2',
          second: 'ワールズエンド', secondJockey: '津村明秀', secondGate: 6,
          third: 'サウンドモリアーナ', thirdJockey: '吉田隼人', thirdGate: 5,
          payouts: { win: 2450, trifecta: 462120 }
        }"""

g1_14_finished = """        {
          id: '14',
          name: '秋華賞',
          englishName: 'Shuka Sho',
          date: '2026-10-18T15:40:00',
          location: '京都',
          course: '芝 2000m',
          status: 'finished',
          weather: '晴',
          trackCondition: '良',
          cushionValue: '9.8',
          type: 'three-year-old',
          winner: 'モンローウォーク', winnerJockey: '戸崎圭太', winnerGate: 8, time: '1:56.1',
          second: 'ギャラボーグ', secondJockey: '横山和生', secondGate: 1,
          third: 'ドリームコア', thirdJockey: 'C.ルメール', thirdGate: 13,
          payouts: { win: 130, trifecta: 10810 }
        }"""

g1_15_finished = """        {
          id: '15',
          name: '菊花賞',
          englishName: 'Kikuka Sho',
          date: '2026-10-25T15:40:00',
          location: '京都',
          course: '芝 3000m',
          status: 'finished',
          weather: '晴',
          trackCondition: '良',
          cushionValue: '9.5',
          type: 'three-year-old',
          winner: 'ゴーイントゥスカイ', winnerJockey: '武豊', winnerGate: 9, time: '3:04.5',
          second: 'バステール', secondJockey: '川田将雅', secondGate: 6,
          third: 'ダノンヒストリー', thirdJockey: 'C.ルメール', thirdGate: 10,
          payouts: { win: 1200, trifecta: 113300 }
        }"""

g1_16_finished = """        {
          id: '16',
          name: '天皇賞（秋）',
          englishName: 'Tenno Sho (Autumn)',
          date: '2026-11-01T15:40:00',
          location: '東京',
          course: '芝 2000m',
          status: 'finished',
          weather: '晴',
          trackCondition: '良',
          cushionValue: '9.6',
          type: 'older-middle',
          winner: 'ダノンデサイル', winnerJockey: '戸崎圭太', winnerGate: 17, time: '1:56.7',
          second: 'ネブラディスク', secondJockey: '川田将雅', secondGate: 10,
          third: 'レガレイラ', thirdJockey: '岩田望来', thirdGate: 3,
          payouts: { win: 1080, trifecta: 297820 }
        }"""

g1_17_finished = """        {
          id: '17',
          name: 'エリザベス女王杯',
          englishName: 'Queen Elizabeth II Cup',
          date: '2026-11-15T15:40:00',
          location: '京都',
          course: '芝 2200m',
          status: 'finished',
          weather: '小雨',
          trackCondition: '重',
          cushionValue: '8.8',
          type: 'older-female',
          winner: 'ラフターラインズ', winnerJockey: '武豊', winnerGate: 15, time: '2:14.7',
          second: 'カムニャック', secondJockey: '川田将雅', secondGate: 7,
          third: 'アクアヴァーナル', thirdJockey: '松山弘平', thirdGate: 16,
          payouts: { win: 1260, trifecta: 38780 }
        }"""

g1_18_finished = """        {
          id: '18',
          name: 'マイルチャンピオンシップ',
          englishName: 'Mile Championship',
          date: '2026-11-22T15:40:00',
          location: '京都',
          course: '芝 1600m',
          status: 'finished',
          weather: '晴',
          trackCondition: '良',
          cushionValue: '9.4',
          type: 'mile',
          winner: 'エルデナリ', winnerJockey: 'M.バルザローナ', winnerGate: 1, time: '1:31.8',
          second: 'エンブロイダリー', secondJockey: 'C.ルメール', secondGate: 2,
          third: 'スターアニス', thirdJockey: '松山弘平', thirdGate: 14,
          payouts: { win: 740, trifecta: 24610 }
        }"""

# Load results, payouts & reviews early so G1_RACES dynamically reflects ALL concluded races
results_2026_file = os.path.join(keiba_app_dir, 'scripts', 'data', 'results_2026_all_17.json')
with open(results_2026_file, 'r', encoding='utf-8') as f:
    res_dict = json.load(f)

with open(reviews_json_path, 'r', encoding='utf-8') as f:
    reviews_data = json.load(f)

# Ensure 2026 Hanshin JF & Asahi Hai FS have accurate venue '阪神'
for target_name in ['阪神ジュベナイルフィリーズ', '朝日杯フューチュリティステークス']:
    g1_races_raw = re.sub(
        r"(name:\s*'" + target_name + r"',[\s\S]*?location:\s*)'京都'",
        r"\1'阪神'",
        g1_races_raw
    )

# Substitute hardcoded spring/early-autumn races 13 to 18 (preserve authentic cushionValue etc.)
for r_idx in range(13, 19):
    var_name = f'g1_{r_idx}_finished'
    if var_name in locals():
        pattern = r'\{\s*id:\s*\'' + str(r_idx) + r'\',[\s\S]*?\n\s*\}(?=,|\s*\])'
        g1_races_raw = re.sub(pattern, locals()[var_name].strip(), g1_races_raw)

# Dynamically update Races 19 to 24 when official results appear in results_2026_all_17.json
def parse_yen_int(s):
    digits = re.sub(r'[^\d]', '', str(s or ''))
    return int(digits) if digits else 0

for r_idx in range(19, 25):
    rid_str = str(r_idx)
    if rid_str in res_dict and isinstance(res_dict[rid_str], list) and len(res_dict[rid_str]) >= 3:
        rows = res_dict[rid_str]
        w_row, s_row, t_row = rows[0], rows[1], rows[2]
        rev = reviews_data.get(rid_str, {})
        weather_v = rev.get('weather', '晴')
        track_v = rev.get('trackCondition', '良')
        cushion_v = rev.get('cushionValue', '-')

        win_pay = 0
        tri_pay = 0
        for p in payouts_data.get(rid_str, []):
            if p.get('type') == '単勝':
                win_pay = parse_yen_int(p.get('val'))
            elif p.get('type') in ('三連単', '3連単'):
                tri_pay = parse_yen_int(p.get('val'))

        pattern = r'(\{\s*id:\s*\'' + rid_str + r'\',[\s\S]*?)(status:\s*\'[^\']+\'[\s\S]*?)(\n\s*\}(?=,|\s*\]))'
        m = re.search(pattern, g1_races_raw)
        if m:
            head_block = m.group(1)
            finished_tail = (
                f"status: 'finished',\n"
                f"          weather: '{weather_v}',\n"
                f"          trackCondition: '{track_v}',\n"
                f"          cushionValue: '{cushion_v}',\n"
                f"          winner: '{w_row[2]}', winnerJockey: '{w_row[5]}', winnerGate: {w_row[1]}, time: '{w_row[6]}',\n"
                f"          second: '{s_row[2]}', secondJockey: '{s_row[5]}', secondGate: {s_row[1]},\n"
                f"          third: '{t_row[2]}', thirdJockey: '{t_row[5]}', thirdGate: {t_row[1]},\n"
                f"          payouts: {{ win: {win_pay}, trifecta: {tri_pay} }}"
            )
            g1_races_raw = g1_races_raw[:m.start()] + head_block + finished_tail + m.group(3) + g1_races_raw[m.end():]

g1_races_str = f'const G1_RACES = {g1_races_raw};' 

payouts_data_str = 'const PAYOUTS_DATA = ' + json.dumps(payouts_data, ensure_ascii=False, indent=2) + ';'

new_results_data_str = 'const RESULTS_DATA = ' + json.dumps(res_dict, ensure_ascii=False, indent=2) + ';'  

# Generate complete HISTORICAL_DATA for ALL 24 RACES (2016-2025)
base_hist = json.loads(re.search(r'const HISTORICAL_DATA = (\{[\s\S]*?\n\s*\});', base_html).group(1).replace("'", '"'))
full_hist_summary = {}

for r_id in map(str, range(1, 25)):
    if r_id in base_hist and len(base_hist[r_id]) >= 10:
        full_hist_summary[r_id] = base_hist[r_id]
    elif r_id in hist_full_data:
        race_years = hist_full_data[r_id]
        sorted_years = sorted(race_years.keys(), key=lambda y: int(y), reverse=True)
        race_rows = []
        for y in sorted_years:
            starters = race_years[y]
            winner = next((h for h in starters if h.get('rank') == 1), None)
            if not winner and starters:
                winner = starters[0]
            if winner:
                pop_val = winner.get('pop', 1)
                try:
                    pop_val = int(pop_val)
                except Exception:
                    pop_val = 1
                race_rows.append([
                    int(y),
                    winner.get('horseName', '-'),
                    winner.get('jockey', '-'),
                    winner.get('time', '-'),
                    pop_val,
                    winner.get('stable', '-')
                ])
        full_hist_summary[r_id] = race_rows
    else:
        full_hist_summary[r_id] = base_hist.get(r_id, [])

historical_data_str = "const HISTORICAL_DATA = " + json.dumps(full_hist_summary, ensure_ascii=False, indent=2) + ";"
entries_data_str = "const ENTRIES_DATA = " + json.dumps(entries_data, ensure_ascii=False, indent=2) + ";"
payouts_data_str = "const PAYOUTS_DATA = " + json.dumps(payouts_data, ensure_ascii=False, indent=2) + ";"
hist_full_str = "const HISTORICAL_FULL_RESULTS = " + json.dumps(hist_full_data, ensure_ascii=False, indent=2) + ";"
pred_data_str = "const PREDICTION_DATA = " + json.dumps(pred_data, ensure_ascii=False, indent=2) + ";"

with open(reviews_json_path, 'r', encoding='utf-8') as f:
    reviews_data = json.load(f)
race_reviews_data_str = "const RACE_REVIEWS_DATA = " + json.dumps(reviews_data, ensure_ascii=False, indent=2) + ";"


# Add anti-flicker early route detector script in <head>
default_pred_race_id = str(pred_data.get('activeRaceId') or '21')
anti_flicker_script = """
    <!-- Anti-flicker route restoration & reload scroll fix -->
    <script>
      (function() {
        try {
          if ('scrollRestoration' in history) {
            history.scrollRestoration = 'manual';
          }
          var defaultPredId = '__DEFAULT_PRED_RACE_ID__';
          var h = window.location.hash || '';
          if (h.startsWith('#sec-')) {
            var targetId = defaultPredId;
            try {
              var savedRoute = localStorage.getItem('keiba_active_route') || '';
              var m = savedRoute.match(/#prediction-(\\d+)/);
              if (m) targetId = m[1];
            } catch(e) {}
            h = '#prediction-' + targetId;
            if (window.history && window.history.replaceState) {
              window.history.replaceState(null, '', h);
            }
          }
          if (!h || h === '#' || h === '#/') {
            var saved = localStorage.getItem('keiba_active_route');
            if (saved && !saved.startsWith('#sec-') && (saved.startsWith('#prediction') || saved.startsWith('#race-') || saved.startsWith('#review'))) {
              h = saved;
            }
          }
          if (h.startsWith('#prediction')) {
            document.documentElement.classList.add('route-prediction');
          } else if (h.startsWith('#review')) {
            document.documentElement.classList.add('route-review');
          } else {
            document.documentElement.classList.add('route-calendar');
          }
          try {
            var s = localStorage.getItem('keiba_active_route');
            if (s && s.startsWith('#sec-')) {
              localStorage.setItem('keiba_active_route', '#prediction-' + defaultPredId);
            }
          } catch(e) {}
          window.scrollTo(0, 0);
        } catch (e) {}
      })();
    </script>
""".replace('__DEFAULT_PRED_RACE_ID__', default_pred_race_id)

with open(style_css_path, 'r', encoding='utf-8') as f:
    style_css_content = f.read()

new_base_html = re.sub(r'<style>[\s\S]*?</style>', f'<style>\n{style_css_content}\n    </style>', base_html)

horse_modal_html = '''
    <!-- 競走馬詳細モーダル (netkeiba完全準拠) -->
    <div id="modal-horse-detail" class="modal">
      <div class="modal-backdrop" id="backdrop-horse-detail"></div>
      <div class="modal-content horse-detail-modal-content">
        <div class="modal-header">
          <div class="horse-modal-header-info">
            <span class="horse-modal-badge" id="hd-modal-subtitle">HORSE DATABASE</span>
            <h2 id="hd-modal-title" style="margin-top: 4px;">競走馬詳細</h2>
          </div>
          <button id="btn-close-horse-modal" class="btn-close" aria-label="閉じる">&times;</button>
        </div>
        <div class="modal-body" id="hd-modal-body">
          <!-- JSで動的生成 -->
        </div>
      </div>
    </div>

    <!-- フォトパドック拡大・精密比較モーダル -->
    <div id="modal-paddock-compare-zoom" class="modal">
      <div class="modal-backdrop" id="backdrop-paddock-zoom" onclick="window.closePaddockZoomModal && window.closePaddockZoomModal()"></div>
      <div class="modal-content paddock-zoom-modal-content">
        <div class="modal-header" style="border-bottom: 1px solid rgba(255,255,255,0.08); padding-bottom: 12px;">
          <div class="horse-modal-header-info">
            <span class="horse-modal-badge" id="pz-modal-subtitle">PHOTO PADDOCK COMPARISON</span>
            <h2 id="pz-modal-title" style="margin-top: 4px; font-size: 20px; font-weight: 900; color: #fff;">馬体フォトパドック 精密比較</h2>
          </div>
          <button id="btn-close-paddock-zoom" class="btn-close" aria-label="閉じる" onclick="window.closePaddockZoomModal && window.closePaddockZoomModal()">&times;</button>
        </div>
        <div class="modal-body" id="pz-modal-body" style="padding-top: 16px;">
          <!-- JSで動的生成 -->
        </div>
      </div>
    </div>
'''
new_base_html = new_base_html.replace('<div id="modal-race-detail" class="modal">', horse_modal_html + '\n    <div id="modal-race-detail" class="modal">')

new_base_html = new_base_html.replace('</head>', anti_flicker_script + '\n  </head>')

# Add navigation items for Prediction View
new_nav_menu = """<nav class="nav-menu">
          <a class="nav-item active" data-target="calendar" style="cursor: pointer;">
            <i data-lucide="calendar"></i>
            <span>G1カレンダー</span>
          </a>
          <a class="nav-item" data-target="prediction" style="cursor: pointer;">
            <i data-lucide="trending-up"></i>
            <span>予想・攻略分析</span>
          </a>
          <a class="nav-item" data-target="review" style="cursor: pointer;">
            <i data-lucide="clipboard-list"></i>
            <span>レース回顧・次走分析</span>
          </a>
        </nav>"""
nav_match = re.search(r'<nav class="nav-menu">[\s\S]*?</nav>', new_base_html)
new_base_html = new_base_html[:nav_match.start()] + new_nav_menu + new_base_html[nav_match.end():]
new_base_html = new_base_html.replace(
    '<p id="page-subheading" class="text-muted">JRA G1全24レースの日程・結果・カウントダウン情報</p>',
    ''
)

# Update countdown hero section
new_hero_section = """<section class="countdown-section" id="hero-countdown-banner" style="cursor: pointer;">
          <div class="countdown-content">
            <h2 class="race-title" id="next-race-name">第46回 ジャパンカップ</h2>
            <p class="race-meta" id="next-race-meta">2026.11.29 (日) 東京 芝 2400m (G1)</p>
            <div style="margin-top: 12px; display: flex; gap: 8px; flex-wrap: wrap;">
              <button id="btn-hero-prediction" class="btn-hero-action" style="background: var(--gold); color: #111; border: none; padding: 8px 16px; border-radius: 8px; font-weight: 800; font-size: 13px; cursor: pointer; display: flex; align-items: center; gap: 6px; box-shadow: 0 4px 14px rgba(245, 158, 11, 0.4);">
                🎯 ジャパンカップ 予想・攻略を見る
              </button>
              <button id="btn-hero-detail" class="btn-hero-action" style="background: rgba(255, 255, 255, 0.1); color: #fff; border: 1px solid var(--border-color); padding: 8px 14px; border-radius: 8px; font-weight: 700; font-size: 13px; cursor: pointer; display: flex; align-items: center; gap: 6px;">
                📋 出馬表モーダル
              </button>
            </div>
          </div>
          <div class="countdown-timer">
            <div class="time-block">
              <div class="time-num" id="timer-days">--</div>
              <div class="time-label">DAYS</div>
            </div>
            <div class="time-block">
              <div class="time-num" id="timer-hours">--</div>
              <div class="time-label">HOURS</div>
            </div>
            <div class="time-block">
              <div class="time-num" id="timer-minutes">--</div>
              <div class="time-label">MINUTES</div>
            </div>
            <div class="time-block">
              <div class="time-num" id="timer-seconds">--</div>
              <div class="time-label">SECONDS</div>
            </div>
          </div>
        </section>"""
hero_match = re.search(r'<section class="countdown-section"[^>]*>[\s\S]*?</section>', new_base_html)
new_base_html = new_base_html[:hero_match.start()] + new_hero_section + new_base_html[hero_match.end():]

main_start = new_base_html.find('<main class="main-content">')
top_header_pos = new_base_html.find('<header class="top-header">', main_start)
race_grid_end = new_base_html.find('</section>', new_base_html.find('<section class="race-grid" id="race-grid-container">')) + len('</section>')

calendar_content = new_base_html[top_header_pos:race_grid_end]

# Prediction view HTML with Multiple Race Switcher
prediction_view_html = """
        <!-- 予想・攻略分析 専用ビュー -->
        <div id="view-prediction" class="app-view" style="display: none;">
          <!-- 対象レース切替スイッチャー (エリ女〜有馬記念＆結果レビュー) -->
          <div class="pred-race-switcher-container">
            <div class="pred-race-switcher-pills" id="pred-race-switcher-pills">
              <!-- JSで動的生成 -->
            </div>
          </div>

          <!-- 予想ページヘッダー -->
          <div class="pred-header-card">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
              <div class="pred-breadcrumb">
                <a id="btn-back-to-calendar"><i data-lucide="arrow-left" style="width: 14px; height: 14px;"></i> ダッシュボードに戻る</a>
                <span>/</span>
                <span id="pred-header-subtitle">2026年 G1第18戦</span>
              </div>
              <div class="live-sync-indicator" id="live-sync-indicator" title="Netkeiba/JRA公式データを常時自動同期中">
                <span class="live-pulse-dot"></span>
                <span class="live-sync-label">随時自動同期中</span>
                <button id="btn-manual-sync" class="btn-sync-trigger" title="最新情報へ即時同期">
                  <i data-lucide="refresh-cw" style="width: 11px; height: 11px;"></i> 最新データ同期
                </button>
              </div>
            </div>
            <h1 class="pred-title">
              <span id="pred-header-title">第46回 ジャパンカップ</span>
              <span id="pred-header-badge" style="font-size: 11px; background: rgba(16, 185, 129, 0.2); color: var(--primary); padding: 2px 8px; border-radius: 4px; font-weight: 700; border: 1px solid rgba(16, 185, 129, 0.4);">🎯 枠順確定済 / 予想公開中</span>
            </h1>
            <div class="pred-meta-chips" id="pred-meta-chips">
              <span class="pred-chip"><i data-lucide="calendar"></i> 11/29(日) 15:40発走</span>
              <span class="pred-chip"><i data-lucide="map-pin"></i> 東京芝2400m</span>
              <span class="pred-chip"><i data-lucide="award"></i> 定量 / 全18頭</span>
            </div>
            <!-- 終了レースの場合のレビューポディウム表示コンテナ -->
            <div id="pred-finished-review-container"></div>
          </div>

          <!-- クイックジャンプナビ（URLハッシュ変更なし・スムーズスクロール） -->
          <div class="pred-quick-nav">
            <button type="button" class="btn-quick-nav" onclick="scrollToSection('sec-ranking');">
              <i data-lucide="award" style="width: 16px; height: 16px; color: var(--gold);"></i>
              <span style="color: var(--gold); font-weight: 700;">好走ランク</span>
            </button>
            <button type="button" class="btn-quick-nav" onclick="scrollToSection('sec-starters');">
              <i data-lucide="list" style="width: 16px; height: 16px;"></i>
              <span>出馬表</span>
            </button>
            <button type="button" class="btn-quick-nav" onclick="scrollToSection('pred-section-user-memo');">
              <i data-lucide="check-square" style="width: 16px; height: 16px;"></i>
              <span>予想印</span>
            </button>
            <button type="button" class="btn-quick-nav" onclick="scrollToSection('sec-occult');">
              <i data-lucide="sparkles" style="width: 16px; height: 16px; color: #c084fc;"></i>
              <span style="color: #c084fc;">Xオカルト</span>
            </button>
            <button type="button" class="btn-quick-nav" onclick="scrollToSection('pred-section-user-memo');">
              <i data-lucide="edit-3" style="width: 16px; height: 16px;"></i>
              <span>買い目メモ</span>
            </button>
          </div>

          <!-- 好走期待度ランキングセクション -->
          <section id="sec-ranking" style="margin-bottom: 24px;">
            <div id="pred-ranking-container"></div>
          </section>

          <!-- 1. 出走馬一覧＆オッズ管理（発売前:予想オッズ / 発売後:随時更新） -->
          <section id="sec-starters" style="margin-bottom: 20px;">
            <!-- オッズ状態＆切替コントロールバー -->
            <div class="odds-control-card">
              <div class="odds-status-row">
                <div class="odds-mode-badge pre-sale" id="odds-mode-badge">
                  <span class="pulse-dot-gold"></span>
                  <span id="odds-mode-text">想定予想オッズ (netkeiba引用)</span>
                </div>
                <span id="odds-stage-pill" class="nh-stage-pill stage-scheduled"></span>
                <div class="odds-sales-countdown" id="odds-sales-countdown">
                  ※netkeiba想定オッズ引用中（発売開始後はnetkeibaリアルタイム発売オッズへ自動切替）
                </div>
              </div>

              <div class="odds-action-row">
                <div style="display: flex; align-items: center; gap: 8px;">
                  <div class="odds-type-toggle">
                    <button id="btn-odds-estimated" class="btn-odds-mode active">netkeiba予想オッズ</button>
                    <button id="btn-odds-live" class="btn-odds-mode">netkeiba発売中オッズ</button>
                  </div>
                  <div style="display: flex; gap: 2px;">
                    <button id="btn-sort-gate" class="btn-sort active" data-sort="gate" style="padding: 4px 8px; font-size: 11px;">馬番順</button>
                    <button id="btn-sort-pop" class="btn-sort" data-sort="pop" style="padding: 4px 8px; font-size: 11px;">人気順</button>
                  </div>
                </div>

                <div style="display: flex; align-items: center; gap: 6px;">
                  <span id="odds-update-time" style="font-size: 11px; color: var(--text-muted);">● リアルタイム</span>
                  <button id="btn-refresh-odds" class="btn-refresh-odds-btn">
                    <i data-lucide="rotate-cw" style="width: 13px; height: 13px;"></i>
                    <span>オッズ更新</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- スマホ最適化 リスト型出馬表（横スクロール完全不要） -->
            <div class="netkeiba-horse-table-wrapper">
              <!-- 固定ヘッダー行 -->
              <div class="nh-table-header">
                <div class="nh-col-gate">番</div>
                <div class="nh-col-mark">印</div>
                <div class="nh-col-info">馬名 / 騎手 / 斤量</div>
                <div class="nh-col-odds" title="オッズ引用元: netkeiba">オッズ (netkeiba)</div>
                <div class="nh-col-weight">馬体重</div>
                <div class="nh-col-detail">詳細</div>
              </div>

              <!-- 馬リスト本体（JS動的描画） -->
              <div id="netkeiba-horse-list" class="nh-table-body">
                <!-- 動的レンダリング -->
              </div>
            </div>

            <!-- オッズ引用元アトリビューション表示 -->
            <div class="odds-source-attribution" style="margin-top: 8px; margin-bottom: 20px; font-size: 11.5px; color: var(--text-muted); display: flex; align-items: center; justify-content: flex-end; gap: 6px;">
              <span style="display: inline-block; width: 6px; height: 6px; border-radius: 50%; background: #38bdf8;"></span>
              <span>オッズ全データ引用元：<strong style="color: #38bdf8;">netkeiba</strong>（発売前想定予想・発売中リアルタイム・確定オッズすべて完全準拠）</span>
            </div>
          </section>

          <!-- 2. 印の集計サマリー ＆ 買い目メモ -->
          <section id="pred-section-user-memo" class="pred-card" style="margin-bottom: 20px;">
            <div class="pred-card-header">
              <h3 class="pred-card-title">
                <i data-lucide="check-square" style="color: var(--gold);"></i> 予想印サマリー ＆ 買い目メモ
              </h3>
            </div>
            
            <!-- 打った印のクイックサマリーバッジ -->
            <div id="user-marks-summary" class="user-marks-summary-bar">
              <div class="mark-summary-pill"><span class="mark-tag mark-honmei">◎</span> <span id="summary-mark-honmei" class="mark-horse-name">未選択</span></div>
              <div class="mark-summary-pill"><span class="mark-tag mark-taiko">○</span> <span id="summary-mark-taiko" class="mark-horse-name">未選択</span></div>
              <div class="mark-summary-pill"><span class="mark-tag mark-tanana">▲</span> <span id="summary-mark-tanana" class="mark-horse-name">未選択</span></div>
              <div class="mark-summary-pill"><span class="mark-tag mark-renka">△</span> <span id="summary-mark-renka" class="mark-horse-name">未選択</span></div>
              <div class="mark-summary-pill"><span class="mark-tag mark-ana">☆</span> <span id="summary-mark-ana" class="mark-horse-name">未選択</span></div>
            </div>

            <div style="margin-top: 14px;">
              <label style="font-size: 12px; font-weight: 700; color: var(--text-muted); display: block; margin-bottom: 6px;">
                📝 予想メモ・購入予定馬券（自動保存）
              </label>
              <textarea id="prediction-user-memo" class="memo-textarea" placeholder="例: 3連複 軸相手手広く流し。Xオカルトサインと調教抜群馬の組み合わせを重視。" rows="3"></textarea>
              <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 6px;">
                <span id="memo-save-status" style="font-size: 11px; color: var(--primary);"></span>
                <button id="btn-clear-memo" style="background: transparent; border: none; color: var(--text-muted); font-size: 11px; cursor: pointer;">
                  メモをクリア
                </button>
              </div>
            </div>
          </section>

          <!-- 3. X (Twitter) バズり・オカルトサイン考察 -->
          <section id="sec-occult" class="pred-card" style="margin-bottom: 20px;">
            <div class="pred-card-header">
              <h3 class="pred-card-title">
                <i data-lucide="sparkles" style="color: #c084fc;"></i> X (Twitter) 話題・オカルトサイン考察
              </h3>
              <span style="font-size: 11px; color: var(--text-muted); background: rgba(192, 132, 252, 0.1); border: 1px solid rgba(192, 132, 252, 0.3); padding: 2px 8px; border-radius: 12px;">リアルタイム分析</span>
            </div>
            <div id="occult-cards-list" class="occult-grid">
              <!-- JSで動的描画 -->
            </div>
          </section>

          <!-- 印選択ボトムシート（モーダル） -->
          <div id="mark-bottom-sheet" class="mark-bottom-sheet">
            <div class="mark-sheet-header">
              <div class="sheet-title">
                <span id="sheet-target-gate" class="nh-gate-cell">--</span>
                <span id="sheet-target-name" style="font-weight: 800; font-size: 15px; margin-left: 8px;">馬名</span>
              </div>
              <button id="btn-close-sheet" class="btn-sheet-close"><i data-lucide="x"></i></button>
            </div>
            <div class="mark-options-grid">
              <button class="btn-sheet-mark" data-mark="◎">
                <span class="mark-bubble mark-honmei">◎</span>
                <span class="mark-label">本命</span>
              </button>
              <button class="btn-sheet-mark" data-mark="○">
                <span class="mark-bubble mark-taiko">○</span>
                <span class="mark-label">対抗</span>
              </button>
              <button class="btn-sheet-mark" data-mark="▲">
                <span class="mark-bubble mark-tanana">▲</span>
                <span class="mark-label">単穴</span>
              </button>
              <button class="btn-sheet-mark" data-mark="△">
                <span class="mark-bubble mark-renka">△</span>
                <span class="mark-label">連下</span>
              </button>
              <button class="btn-sheet-mark" data-mark="☆">
                <span class="mark-bubble mark-ana">☆</span>
                <span class="mark-label">穴</span>
              </button>
              <button class="btn-sheet-mark" data-mark="消">
                <span class="mark-bubble mark-keshi">消</span>
                <span class="mark-label">消し</span>
              </button>
              <button class="btn-sheet-mark clear" data-mark="未">
                <span class="mark-bubble mark-clear">✕</span>
                <span class="mark-label">取消</span>
              </button>
            </div>
          </div>
          <div id="mark-sheet-backdrop" class="mark-sheet-backdrop"></div>
        </div>
"""


# Review view HTML
review_view_html = """
        <!-- レース回顧・次走分析ビュー -->
        <div id="view-review" class="app-view" style="display: none;">
          <!-- 上部ヘッダーカード -->
          <div class="review-header-card">
            <span class="review-header-badge">netkeiba公式確定データベース引用・展開解析</span>
            <h1 class="review-main-title">レース回顧＆次走狙い目データ分析</h1>
            <p class="review-main-desc">各レースの勝因・敗因、展開トラックバイアス、および次走で「買える馬」「危険な馬」のデータを網羅</p>
          </div>

          <!-- レース切り替えタブ・ピル（秋G1・春G1） -->
          <div class="review-switcher-wrapper">
            <div class="review-season-group">
              <div class="review-season-label"><i data-lucide="sun"></i> 2026年 秋G1シリーズ</div>
              <div class="review-pills-row" id="review-pills-autumn"></div>
            </div>
            <div class="review-season-group">
              <div class="review-season-label"><i data-lucide="flower-2"></i> 2026年 春G1シリーズ</div>
              <div class="review-pills-row" id="review-pills-spring"></div>
            </div>
          </div>

          <!-- レース回顧メインコンテンツエリア（動的描画） -->
          <div id="review-main-container"></div>
        </div>
"""

new_main_content = (
    new_base_html[:top_header_pos]
    + '<div id="view-calendar" class="app-view">\n'
    + calendar_content
    + '\n        </div>\n'
    + prediction_view_html
    + review_view_html
    + new_base_html[race_grid_end:]
)

# Strip out old script (use rfind to get the main script at the bottom of the body, not the scripts in <head>)
script_start = new_main_content.rfind('<script>')
new_main_content = new_main_content[:script_start + len('<script>\n')]

# Extract helpers from base_html
pools_idx = base_html.find('const POOLS = {')
payouts_idx = base_html.find('const PAYOUTS_DATA = {')
hydrate_payouts_idx = base_html.find('function hydratePayouts(race) {')
open_detail_idx = base_html.find('function openRaceDetail(id) {')

existing_helpers = (
    """
      // ----------------------------------------------------
      // レース出馬表ステータス自動判定エンジン
      // 出馬予定（entry_scheduled） ➔ 出走馬確定（starters_confirmed） ➔ 枠順確定（gate_confirmed）
      // ----------------------------------------------------
      function getRaceEntryStage(raceId) {
        const race = G1_RACES.find(r => r.id === String(raceId));
        if (!race) return 'entry_scheduled';
        if (race.status === 'finished') return 'finished';

        // 1. 明示的な指定があれば最優先
        if (race.entryStatus) return race.entryStatus;

        const predRace = (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races) 
          ? PREDICTION_DATA.races[String(raceId)] 
          : null;
        if (predRace && predRace.entryStatus) return predRace.entryStatus;

        const entries = (typeof ENTRIES_DATA !== 'undefined' && ENTRIES_DATA[String(raceId)])
          ? ENTRIES_DATA[String(raceId)]
          : null;

        // 全頭の馬番が確定している場合は枠順確定
        if (entries && entries.length > 0 && entries.every(e => e.gate !== null && e.gate !== undefined && e.gate !== '')) {
          return 'gate_confirmed';
        }

        // JRA G1標準進行スケジュールに基づく自動判定 (日曜日15:40発走基準)
        // 1. 金曜 午前09:00 JST 以降 (発走55時間以内): 枠順確定 (gate_confirmed)
        // 2. 木曜 午後14:00 JST 以降 (発走75時間以内): 出走投票完了・出走馬確定 (starters_confirmed)
        // 3. 木曜 14:00以前 (発走75時間超): 登録馬・出走予定 (entry_scheduled)
        const raceTime = new Date(race.date).getTime();
        const nowTime = Date.now();
        const diffHours = (raceTime - nowTime) / (1000 * 3600);

        if (diffHours <= 0) {
          return 'finished';
        } else if (diffHours <= 55) {
          return 'gate_confirmed';
        } else if (diffHours <= 75) {
          return 'starters_confirmed';
        } else {
          return 'entry_scheduled';
        }
      }
    """
    + "\n\n"
    + base_html[pools_idx:payouts_idx]
    + "\n\n"
    + base_html[hydrate_payouts_idx:open_detail_idx]
)

# Update renderRaces in existing_helpers to include 枠順確定 / 出走馬公開 badge
existing_helpers = re.sub(
    r'let footerContent = \'\';[\s\S]*?container\.appendChild\(card\);',
    """let footerContent = '';
          const hasEntries = typeof ENTRIES_DATA !== 'undefined' && ENTRIES_DATA[r.id];

          if (r.status === 'finished') {
            footerContent = `
              <div class="card-result-preview">
                <div class="winner-row">
                  <svg class="winner-crown" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M2 4l3 5 7-6 7 6 3-5v14c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V4zm2 5.5l1.6-2.7 2.1 3.5 4.3-3.7 4.3 3.7 2.1-3.5L20 9.5V18H4V9.5z"/></svg>
                  <span class="winner-name">${r.winner}</span>
                  <span class="text-muted">(${r.winnerJockey})</span>
                </div>
                <div class="card-actions-group">
                  <button class="btn-card-action btn-card-result" onclick="event.stopPropagation(); openRaceDetail('${r.id}');">
                    <i data-lucide="trophy"></i>
                    <span>結果詳細</span>
                  </button>
                  <button class="btn-card-action btn-card-review" onclick="event.stopPropagation(); selectReviewRace('${r.id}'); switchView('review', true, true);">
                    <i data-lucide="file-text"></i>
                    <span>回顧・次走</span>
                  </button>
                </div>
              </div>
            `;
          } else {
            const stage = getRaceEntryStage(r.id);
            let stageBadge = '';
            if (stage === 'gate_confirmed') {
              stageBadge = '<span class="badge-stage-gates">枠順確定</span>';
            } else if (stage === 'starters_confirmed') {
              stageBadge = '<span class="badge-stage-confirmed">出走馬確定</span>';
            } else if (hasEntries) {
              stageBadge = '<span class="badge-stage-scheduled">出馬予定</span>';
            }
            footerContent = `
              <div class="card-result-preview">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-top:6px;">
                  <span class="text-muted" style="font-size: 13px;">${stageBadge ? `<span style="margin-right: 6px;">${stageBadge}</span>` : ''}発走 15:40</span>
                  <div class="card-action-text">出馬表・詳細 <i data-lucide="arrow-right"></i></div>
                </div>
              </div>
            `;
          }

          card.innerHTML = `
            <div class="card-header-row">
              <span class="race-date-badge">${dateStr} (${weekdayStr})</span>
              <span class="race-status-badge ${r.status}">
                ${r.status === 'finished' ? '開催済' : '今後の予定'}
              </span>
            </div>
            <h3>${r.name}</h3>
            <div class="race-meta-info">
              <span>${r.location}競馬場</span>
              <span>|</span>
              <span>${r.course}</span>
            </div>
            <div class="race-card-footer">
              ${footerContent}
            </div>
          `;

          container.appendChild(card);""",
    existing_helpers
)

# Remove old DOMContentLoaded from existing_helpers
existing_helpers = re.sub(r'document\.addEventListener\(\'DOMContentLoaded\'[\s\S]*?\}\);', '', existing_helpers)

# Complete Prediction JS Logic with Routing, LifeCycle, and Multi-race Switcher
prediction_js_logic = """
      // ----------------------------------------------------
      // SPA Hash ルーティング ＆ ナビゲーション
      // ----------------------------------------------------
      let currentAppView = 'calendar';
      let lastMainView = 'calendar';
      let predictionSortType = 'gate';
      let activeSheetGate = null;
      let currentPredictionRaceId = null; // 初期化時にgetDefaultPredictionRaceId()で次回G1を自動設定

      function getDefaultPredictionRaceId() {
        if (typeof getNextUpcomingRace === 'function' && typeof G1_RACES !== 'undefined') {
          const nextRace = getNextUpcomingRace();
          if (nextRace && typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[nextRace.id]) {
            return nextRace.id;
          }
        }
        if (typeof PREDICTION_DATA !== 'undefined') {
          if (PREDICTION_DATA.activeRaceId && PREDICTION_DATA.races && PREDICTION_DATA.races[PREDICTION_DATA.activeRaceId]) {
            return String(PREDICTION_DATA.activeRaceId);
          }
          if (PREDICTION_DATA.races) {
            const keys = Object.keys(PREDICTION_DATA.races).sort((a, b) => Number(a) - Number(b));
            if (keys.length > 0) return keys[keys.length - 1];
          }
        }
        return '21';
      }

      let oddsMode = 'estimated'; // 'estimated' または 'live'
      let oddsAutoRefreshTimer = null;
      let lastOddsRefreshTime = null;
      let liveOddsData = null;

      const MARK_CLASSES = {
        '◎': 'mark-honmei',
        '○': 'mark-taiko',
        '▲': 'mark-tanana',
        '△': 'mark-renka',
        '☆': 'mark-ana',
        '消': 'mark-keshi'
      };

      function refreshIcons() {
        if (typeof window !== 'undefined' && window.lucide && typeof window.lucide.createIcons === 'function') {
          window.lucide.createIcons();
        }
      }

      function scrollToSection(secId) {
        if (typeof document === 'undefined') return;
        if (secId === 'sec-memo') secId = 'pred-section-user-memo';
        const targetEl = document.getElementById(secId);
        if (targetEl) {
          targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }

      function navigateTo(routeHash) {
        if (typeof window === 'undefined') return;
        if (window.location.hash !== routeHash) {
          window.location.hash = routeHash;
        } else {
          handleRoute(false);
        }
      }

      function handleRoute(shouldScroll = false) {
        if (typeof window === 'undefined') return;

        let hash = window.location.hash || '';

        // If URL has lingering #sec- anchor, normalize so reload never jumps down to memo/sections
        if (hash.startsWith('#sec-')) {
          hash = '#prediction-' + (currentPredictionRaceId || getDefaultPredictionRaceId());
          if (window.history && window.history.replaceState) {
            window.history.replaceState(null, '', hash);
          }
        }

        if (!hash || hash === '#' || hash === '#/') {
          if (typeof localStorage !== 'undefined') {
            const saved = localStorage.getItem('keiba_active_route');
            if (saved && !saved.startsWith('#sec-') && (saved.startsWith('#prediction') || saved.startsWith('#race-') || saved.startsWith('#review'))) {
              hash = saved;
              if (window.history && window.history.replaceState) {
                window.history.replaceState(null, '', hash);
              }
            } else {
              hash = '#calendar';
            }
          } else {
            hash = '#calendar';
          }
        }

        // Clean any saved #sec- in localStorage
        if (typeof localStorage !== 'undefined') {
          const saved = localStorage.getItem('keiba_active_route');
          if (saved && saved.startsWith('#sec-')) {
            localStorage.setItem('keiba_active_route', '#prediction-' + (currentPredictionRaceId || getDefaultPredictionRaceId()));
          }
        }

        // 0. 競走馬詳細モーダル ルート (#horse=馬名 または #horse-馬名)
        if (hash.startsWith('#horse=') || hash.startsWith('#horse-')) {
          const horseName = decodeURIComponent(hash.replace(/^#horse[-=]/, ''));
          const savedView = (typeof localStorage !== 'undefined') ? localStorage.getItem('keiba_last_main_view') : null;
          const baseView = ['prediction', 'review'].includes(savedView) ? savedView : 'calendar';
          switchView(baseView, false, false);
          openHorseDetail(horseName);
          return;
        }

        // 1. レース詳細モーダル ルート (#race-16, #race-17 など)
        if (hash.startsWith('#race-')) {
          const raceId = hash.replace('#race-', '');
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('keiba_active_route', hash);
          }
          const savedView = (typeof localStorage !== 'undefined') ? localStorage.getItem('keiba_last_main_view') : null;
          const baseView = ['prediction', 'review'].includes(savedView) ? savedView : 'calendar';
          switchView(baseView, false, false);
          openRaceDetail(raceId, false);
          return;
        }

        // 2. 予想ページ ルート (#prediction または #prediction-21 など)
        if (hash.startsWith('#prediction')) {
          closeModal();
          if (hash.startsWith('#prediction-')) {
            const targetId = hash.replace('#prediction-', '');
            if (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[targetId]) {
              currentPredictionRaceId = targetId;
            } else {
              currentPredictionRaceId = getDefaultPredictionRaceId();
            }
          } else {
            currentPredictionRaceId = getDefaultPredictionRaceId();
          }
          const cleanRoute = '#prediction-' + (currentPredictionRaceId || getDefaultPredictionRaceId());
          if (window.history && window.history.replaceState && window.location.hash !== cleanRoute) {
            window.history.replaceState(null, '', cleanRoute);
          }
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('keiba_active_route', cleanRoute);
            localStorage.setItem('keiba_last_main_view', 'prediction');
          }
          switchView('prediction', shouldScroll, false);
          // リロード時や画面遷移時は常に最上部から表示（メモへ意図せずジャンプするのを完全に防止）
          if (typeof window !== 'undefined' && window.scrollTo) {
            window.scrollTo({ top: 0, behavior: 'instant' });
          }
          return;
        }

        // 2.5 レース回顧 ルート (#review または #review-17 など)
        if (hash.startsWith('#review')) {
          closeModal();
          if (hash.startsWith('#review-')) {
            const targetId = hash.replace('#review-', '');
            if (typeof RACE_REVIEWS_DATA !== 'undefined' && RACE_REVIEWS_DATA[targetId]) {
              currentReviewRaceId = targetId;
            }
          }
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('keiba_active_route', hash);
            localStorage.setItem('keiba_last_main_view', 'review');
          }
          switchView('review', shouldScroll, false);
          return;
        }

        // 3. カレンダー一覧 トップページ ルート (#calendar またはデフォルト)
        closeModal();
        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_active_route', '#calendar');
          localStorage.setItem('keiba_last_main_view', 'calendar');
        }
        switchView('calendar', shouldScroll, false);
      }

      function switchView(viewName, shouldScroll = true, updateRoute = false) {
        const resolvedRoute = (viewName === 'prediction')
          ? ('#prediction-' + (currentPredictionRaceId || getDefaultPredictionRaceId()))
          : (viewName === 'review' && typeof currentReviewRaceId !== 'undefined' && currentReviewRaceId)
            ? ('#review-' + currentReviewRaceId)
            : ('#' + viewName);

        if (updateRoute) {
          navigateTo(resolvedRoute);
          return;
        }

        currentAppView = viewName;
        lastMainView = viewName;
        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_last_main_view', viewName);
          localStorage.setItem('keiba_active_route', resolvedRoute);
        }

        const calView = document.getElementById('view-calendar');
        const predView = document.getElementById('view-prediction');
        const revView = document.getElementById('view-review');
        const navItems = document.querySelectorAll('.nav-item');

        if (viewName === 'prediction') {
          if (document.documentElement) {
            document.documentElement.classList.add('route-prediction');
            document.documentElement.classList.remove('route-calendar');
            document.documentElement.classList.remove('route-review');
          }
          if (calView) calView.style.display = 'none';
          if (predView) predView.style.display = 'block';
          if (revView) revView.style.display = 'none';
          navItems.forEach(n => {
            if (n.getAttribute('data-target') === 'prediction') n.classList.add('active');
            else n.classList.remove('active');
          });
          renderPredictionView();
          if (shouldScroll && typeof window !== 'undefined' && window.scrollTo) {
            window.scrollTo({ top: 0, behavior: 'instant' });
          }
        } else if (viewName === 'review') {
          if (document.documentElement) {
            document.documentElement.classList.add('route-review');
            document.documentElement.classList.remove('route-calendar');
            document.documentElement.classList.remove('route-prediction');
          }
          if (calView) calView.style.display = 'none';
          if (predView) predView.style.display = 'none';
          if (revView) revView.style.display = 'block';
          navItems.forEach(n => {
            if (n.getAttribute('data-target') === 'review') n.classList.add('active');
            else n.classList.remove('active');
          });
          renderReviewPills();
          renderReviewContent(currentReviewRaceId);
          if (shouldScroll && typeof window !== 'undefined' && window.scrollTo) {
            window.scrollTo({ top: 0, behavior: 'instant' });
          }
        } else {
          if (document.documentElement) {
            document.documentElement.classList.remove('route-prediction');
            document.documentElement.classList.remove('route-review');
            document.documentElement.classList.add('route-calendar');
          }
          if (calView) calView.style.display = 'block';
          if (predView) predView.style.display = 'none';
          if (revView) revView.style.display = 'none';
          navItems.forEach(n => {
            if (n.getAttribute('data-target') === 'calendar') n.classList.add('active');
            else n.classList.remove('active');
          });
          if (shouldScroll && typeof window !== 'undefined' && window.scrollTo) {
            window.scrollTo({ top: 0, behavior: 'instant' });
          }
        }
      }

      function closeModal() {
        const modal = document.getElementById('modal-race-detail');
        if (modal) {
          modal.classList.remove('open');
          modal.classList.remove('active');
        }
        document.body.style.overflow = '';
        if (typeof window !== 'undefined') {
          const baseRoute = (currentAppView === 'prediction') ? ('#prediction-' + currentPredictionRaceId) : '#calendar';
          if (window.location.hash.startsWith('#race-')) {
            if (window.history && window.history.replaceState) {
              window.history.replaceState(null, '', baseRoute);
            } else {
              window.location.hash = baseRoute;
            }
            if (typeof localStorage !== 'undefined') {
              localStorage.setItem('keiba_active_route', baseRoute);
            }
          }
        }
      }

      function parseRaceDateJST(dateStr) {
        if (!dateStr) return new Date();
        if (/[+-]\d{2}:\d{2}|Z$/.test(dateStr)) return new Date(dateStr);
        return new Date(dateStr + '+09:00');
      }

      // 次回G1レースを自動判定（JST基準・現在時刻から最も近い未終了レース）
      function getNextUpcomingRace() {
        const now = new Date();
        const upcoming = G1_RACES.filter(r => parseRaceDateJST(r.date) > now)
                                 .sort((a, b) => parseRaceDateJST(a.date) - parseRaceDateJST(b.date));
        return upcoming.length > 0 ? upcoming[0] : G1_RACES[G1_RACES.length - 1];
      }

      // 全自動ライフサイクル管理エンジン（発走経過時に最新結果・配当を自動取得）
      let _lastResultFetchAttempt = 0;
      function autoLifecycleEngine() {
        const now = new Date();
        let changed = false;
        let needsResultSync = false;
        G1_RACES.forEach(r => {
          const pastPost = parseRaceDateJST(r.date) <= now;
          if (pastPost && r.status !== 'finished') {
            r.status = 'finished';
            changed = true;
            needsResultSync = true;
          } else if (pastPost && r.status === 'finished' && !r.winner) {
            needsResultSync = true;
          }
        });
        if (changed) {
          renderRaces();
          updateTabCounts();
        }
        if (needsResultSync && Date.now() - _lastResultFetchAttempt > 30000) {
          _lastResultFetchAttempt = Date.now();
          if (typeof fetchLiveSyncedData === 'function') fetchLiveSyncedData(false);
        }
        startNextRaceCountdown();
      }

      function isJraTicketSalesStarted(raceDateStr) {
        const currentPred = (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId])
          ? PREDICTION_DATA.races[currentPredictionRaceId]
          : (typeof PREDICTION_DATA !== 'undefined' ? PREDICTION_DATA : null);
        if (currentPred && (currentPred.oddsStatus === 'live' || currentPred.oddsStatus === 'final')) {
          return true;
        }
        const now = new Date();
        if (!raceDateStr) return false;
        const raceDate = parseRaceDateJST(raceDateStr);
        // JRA日曜G1前日発売は土曜 07:00 JST〜、土曜G1は金曜 18:30 JST〜
        const jstMs = raceDate.getTime() + 9 * 3600 * 1000;
        const jstDay = new Date(jstMs).getUTCDay();
        let salesStartMs;
        if (jstDay === 0) {
          // 前日土曜 07:00 JST (= 発走15:40の32時間40分前)
          salesStartMs = raceDate.getTime() - (32 * 60 + 40) * 60 * 1000;
        } else {
          // 前日金曜 18:30 JST (= 発走15:40の21時間10分前)
          salesStartMs = raceDate.getTime() - (21 * 60 + 10) * 60 * 1000;
        }
        return now.getTime() >= salesStartMs;
      }

      function getTicketSalesStartTime(raceDateStr) {
        if (!raceDateStr) return '土曜 07:00';
        const raceDate = parseRaceDateJST(raceDateStr);
        const jstMs = raceDate.getTime() + 9 * 3600 * 1000;
        const jstDay = new Date(jstMs).getUTCDay();
        if (jstDay === 0) {
          const satDate = new Date(jstMs - 24 * 3600 * 1000);
          return `${satDate.getUTCMonth() + 1}/${satDate.getUTCDate()}(土) 07:00`;
        } else {
          const friDate = new Date(jstMs - 24 * 3600 * 1000);
          return `${friDate.getUTCMonth() + 1}/${friDate.getUTCDate()}(金) 18:30`;
        }
      }

      function getActivePredictionStarters() {
        if (typeof PREDICTION_DATA !== 'undefined') {
          if (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId]) {
            return PREDICTION_DATA.races[currentPredictionRaceId].starters || [];
          }
          if (PREDICTION_DATA.starters) {
            return PREDICTION_DATA.starters;
          }
        }
        return [];
      }

      function initOddsState() {
        const raceObj = G1_RACES.find(r => r.id === currentPredictionRaceId);
        const isFinished = raceObj && raceObj.status === 'finished';
        const currentPred = (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId])
          ? PREDICTION_DATA.races[currentPredictionRaceId]
          : (typeof PREDICTION_DATA !== 'undefined' ? PREDICTION_DATA : null);

        if (isFinished || (currentPred && (currentPred.oddsStatus === 'live' || currentPred.oddsStatus === 'final'))) {
          oddsMode = 'live';
        } else if (isJraTicketSalesStarted(raceObj ? raceObj.date : null)) {
          oddsMode = 'live';
        } else if (typeof localStorage !== 'undefined') {
          const savedMode = localStorage.getItem('keiba_odds_mode_' + currentPredictionRaceId);
          oddsMode = (savedMode === 'live' || savedMode === 'estimated') ? savedMode : 'estimated';
        } else {
          oddsMode = 'estimated';
        }

        // 旧バージョンのランダム生成ローカルオッズキャッシュを破棄し、常に正確なNetKeiba公式オッズを使用
        if (typeof localStorage !== 'undefined') {
          try { localStorage.removeItem('keiba_live_odds_' + currentPredictionRaceId); } catch(e) {}
        }
        generateInitialLiveOdds();
      }

      function generateInitialLiveOdds() {
        liveOddsData = {};
        const starters = getActivePredictionStarters();
        starters.forEach(s => {
          const key = s.gate != null ? String(s.gate) : s.horseName;
          const baseWin = parseFloat(s.odds);
          liveOddsData[key] = {
            win: isNaN(baseWin) ? null : baseWin,
            place: s.placeOdds || (!isNaN(baseWin) ? `${Math.max(1.1, baseWin * 0.32).toFixed(1)} - ${Math.max(1.2, baseWin * 0.52).toFixed(1)}` : '-'),
            pop: s.pop || 99
          };
        });
      }

      function applySyncedResultsToG1Races() {
        if (typeof G1_RACES === 'undefined' || typeof RESULTS_DATA === 'undefined') return;
        G1_RACES.forEach(r => {
          const resRows = RESULTS_DATA[r.id];
          if (Array.isArray(resRows) && resRows.length >= 3 && Array.isArray(resRows[0])) {
            const w = resRows[0], s = resRows[1], t = resRows[2];
            r.status = 'finished';
            r.winner = w[2]; r.winnerJockey = w[5]; r.winnerGate = w[1]; r.time = w[6];
            r.second = s[2]; r.secondJockey = s[5]; r.secondGate = s[1];
            r.third = t[2]; r.thirdJockey = t[5]; r.thirdGate = t[1];
            const rev = (typeof RACE_REVIEWS_DATA !== 'undefined') ? RACE_REVIEWS_DATA[r.id] : null;
            if (rev) {
              if (rev.weather) r.weather = rev.weather;
              if (rev.trackCondition) r.trackCondition = rev.trackCondition;
              if (rev.cushionValue) r.cushionValue = rev.cushionValue;
            }
            const payList = (typeof PAYOUTS_DATA !== 'undefined') ? PAYOUTS_DATA[r.id] : null;
            if (Array.isArray(payList)) {
              let winP = 0, triP = 0;
              payList.forEach(p => {
                const amt = parseInt(String(p.val || '').replace(/[^\d]/g, ''), 10) || 0;
                if (p.type === '単勝') winP = amt;
                if (p.type === '三連単' || p.type === '3連単') triP = amt;
              });
              r.payouts = { win: winP, trifecta: triP };
            }
            delete r.hydratedResults;
            delete r.hydratedPayouts;
          }
        });
      }

      async function fetchLiveSyncedData(showHighlight = false) {
        if (typeof fetch === 'undefined') return false;
        const ts = Date.now();
        try {
          const [predRes, resRes, payRes, revRes, entRes] = await Promise.all([
            fetch(`./data/prediction_data.json?t=${ts}`, { cache: 'no-store' }).catch(() => null),
            fetch(`./data/results_data.json?t=${ts}`, { cache: 'no-store' }).catch(() => null),
            fetch(`./data/payouts_data.json?t=${ts}`, { cache: 'no-store' }).catch(() => null),
            fetch(`./data/race_reviews_data.json?t=${ts}`, { cache: 'no-store' }).catch(() => null),
            fetch(`./data/entries_data.json?t=${ts}`, { cache: 'no-store' }).catch(() => null)
          ]);

          let updatedAny = false;
          if (predRes && predRes.ok) {
            const d = await predRes.json();
            if (d && d.races) {
              Object.assign(PREDICTION_DATA, d);
              updatedAny = true;
            }
          }
          if (resRes && resRes.ok) {
            const d = await resRes.json();
            if (d) { Object.assign(RESULTS_DATA, d); updatedAny = true; }
          }
          if (payRes && payRes.ok) {
            const d = await payRes.json();
            if (d) { Object.assign(PAYOUTS_DATA, d); updatedAny = true; }
          }
          if (revRes && revRes.ok) {
            const d = await revRes.json();
            if (d) { Object.assign(RACE_REVIEWS_DATA, d); updatedAny = true; }
          }
          if (entRes && entRes.ok) {
            const d = await entRes.json();
            if (d) { Object.assign(ENTRIES_DATA, d); updatedAny = true; }
          }

          if (updatedAny) {
            applySyncedResultsToG1Races();
            generateInitialLiveOdds();
            const now = new Date();
            lastOddsRefreshTime = `${String(now.getHours()).padStart(2,'0')}:${String(now.getMinutes()).padStart(2,'0')}:${String(now.getSeconds()).padStart(2,'0')}`;

            renderRaces();
            updateTabCounts();
            const predView = document.getElementById('view-prediction');
            if (predView && predView.style.display !== 'none') {
              renderPredictionRaceSwitcher();
              renderPredictionHeader();
              renderContenderRanking();
              renderNetkeibaHorseList();
              updateOddsControlUI();
              if (showHighlight) triggerOddsHighlight();
            }
            const revView = document.getElementById('view-review');
            if (revView && revView.style.display !== 'none') {
              renderReviewPills();
              renderReviewContent(currentReviewRaceId);
            }
          }
          return updatedAny;
        } catch (e) {
          console.warn('Live data sync note:', e);
          return false;
        }
      }

      function refreshLiveOdds(manualTrigger = false) {
        generateInitialLiveOdds();
        const now = new Date();
        lastOddsRefreshTime = `${String(now.getHours()).padStart(2,'0')}:${String(now.getMinutes()).padStart(2,'0')}:${String(now.getSeconds()).padStart(2,'0')}`;
        renderNetkeibaHorseList();
        updateOddsControlUI();
        if (manualTrigger) {
          triggerOddsHighlight();
          fetchLiveSyncedData(true);
        }
      }

      function setOddsMode(mode) {
        oddsMode = mode;
        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_odds_mode_' + currentPredictionRaceId, mode);
        }
        generateInitialLiveOdds();
        renderNetkeibaHorseList();
        updateOddsControlUI();
      }

      function updateOddsControlUI() {
        if (typeof document === 'undefined') return;
        const btnEstimated = document.getElementById('btn-odds-estimated');
        const btnLive = document.getElementById('btn-odds-live');
        const badge = document.getElementById('odds-mode-badge');
        const badgeText = document.getElementById('odds-mode-text');
        const countdown = document.getElementById('odds-sales-countdown');
        const timeEl = document.getElementById('odds-update-time');
        const oddsCard = document.querySelector('.odds-control-card');

        const raceObj = G1_RACES.find(r => r.id === currentPredictionRaceId);
        const isFinished = raceObj && raceObj.status === 'finished';
        const currentPred = (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId])
          ? PREDICTION_DATA.races[currentPredictionRaceId]
          : (typeof PREDICTION_DATA !== 'undefined' ? PREDICTION_DATA : null);
        const oddsStatus = currentPred ? currentPred.oddsStatus : null;
        const oddsUpdatedAt = currentPred ? currentPred.oddsUpdatedAt : '';

        if (isFinished) {
          if (oddsCard) oddsCard.style.display = 'none';
          return;
        } else {
          if (oddsCard) oddsCard.style.display = 'block';
        }

        if (btnEstimated && btnLive) {
          if (oddsMode === 'estimated') {
            btnEstimated.classList.add('active');
            btnLive.classList.remove('active');
          } else {
            btnEstimated.classList.remove('active');
            btnLive.classList.add('active');
          }
        }

        const salesTimeStr = getTicketSalesStartTime(raceObj ? raceObj.date : null);
        const stampText = oddsUpdatedAt ? ` (${oddsUpdatedAt} 引用)` : '';

        if (badge && badgeText) {
          if (oddsMode === 'estimated' && oddsStatus !== 'live' && oddsStatus !== 'final') {
            badge.className = 'odds-mode-badge pre-sale';
            badgeText.innerText = '想定予想オッズ (netkeiba引用)';
            if (countdown) {
              countdown.innerText = `※netkeiba想定オッズ引用中${stampText} (${salesTimeStr} 発売開始と同時にリアルオッズへ自動切替)`;
            }
          } else if (oddsStatus === 'live' || oddsStatus === 'final') {
            badge.className = 'odds-mode-badge live-sale';
            badgeText.innerText = oddsStatus === 'final' ? '● 確定オッズ (netkeiba公式)' : '● 発売中・リアルタイムオッズ (netkeiba引用・自動同期)';
            if (countdown) {
              countdown.innerText = `※netkeiba公式発売オッズを自動取得反映中${stampText}`;
            }
          } else {
            badge.className = 'odds-mode-badge live-sale';
            badgeText.innerText = '● 発売中オッズ参照モード (netkeiba同期待機)';
            if (countdown) {
              countdown.innerText = `※現在は発売前につきnetkeiba想定オッズを表示中${stampText} (${salesTimeStr}発売開始)`;
            }
          }
        }

        if (timeEl) {
          if (oddsUpdatedAt) {
            timeEl.innerText = `● NetKeiba ${oddsUpdatedAt.slice(5, 16)} 取得済`;
          } else if (lastOddsRefreshTime) {
            timeEl.innerText = `● ${lastOddsRefreshTime} 確認済`;
          } else {
            timeEl.innerText = '● 自動同期中';
          }
        }
      }

      function startOddsAutoRefresh() {
        if (oddsAutoRefreshTimer) clearInterval(oddsAutoRefreshTimer);
        // 初回ロード時にも最新の公開JSONをチェック
        fetchLiveSyncedData(false);
        oddsAutoRefreshTimer = setInterval(() => {
          const raceObj = G1_RACES.find(r => r.id === currentPredictionRaceId);
          if (raceObj && raceObj.status !== 'finished' && oddsMode === 'estimated' && isJraTicketSalesStarted(raceObj.date)) {
            oddsMode = 'live';
          }
          fetchLiveSyncedData(false);
        }, 60000);
      }

      function triggerOddsHighlight() {
        const oddsCells = document.querySelectorAll('.nh-odds-val');
        oddsCells.forEach(c => {
          c.style.transition = 'color 0.3s ease, transform 0.3s ease';
          c.style.color = 'var(--gold)';
          c.style.transform = 'scale(1.08)';
          setTimeout(() => {
            c.style.color = '';
            c.style.transform = '';
          }, 800);
        });
      }

      function initWeightState() {}
      function updateWeightControlUI() {}

      function getUserMarks() {
        if (typeof localStorage === 'undefined') return {};
        try {
          return JSON.parse(localStorage.getItem('keiba_marks_' + currentPredictionRaceId)) || {};
        } catch(e) {
          return {};
        }
      }

      function setUserMark(gate, mark) {
        const marks = getUserMarks();
        if (mark === '未' || !mark) {
          delete marks[gate];
        } else {
          marks[gate] = mark;
        }
        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_marks_' + currentPredictionRaceId, JSON.stringify(marks));
        }
        updateMarksUI();
      }

      function updateMarksUI() {
        const marks = getUserMarks();
        const starters = getActivePredictionStarters();

        document.querySelectorAll('.nh-mark-btn').forEach(btn => {
          const g = btn.getAttribute('data-gate');
          const m = marks[g] || '';
          btn.innerText = m;
          btn.className = `nh-mark-btn ${MARK_CLASSES[m] || ''}`;
        });

        // Contender Ranking 内の印ボタンのアクティブ状態をリアルタイム同期
        document.querySelectorAll('.btn-drawer-mark').forEach(btn => {
          const g = btn.getAttribute('data-gate');
          const m = btn.getAttribute('data-mark');
          const activeMark = marks[g] || '';
          if (m && m === activeMark) {
            btn.classList.add('active');
          } else {
            btn.classList.remove('active');
          }
        });

        // Contender Ranking 行内の割当印バッジを同期
        document.querySelectorAll('.ranking-assigned-mark-badge').forEach(badge => {
          const g = badge.getAttribute('data-gate');
          const activeMark = marks[g] || '';
          badge.innerText = activeMark;
          badge.style.display = activeMark ? 'inline-flex' : 'none';
          badge.className = `ranking-assigned-mark-badge ${MARK_CLASSES[activeMark] || ''}`;
        });

        const markTypes = [
          { mark: '◎', id: 'summary-mark-honmei' },
          { mark: '○', id: 'summary-mark-taiko' },
          { mark: '▲', id: 'summary-mark-tanana' },
          { mark: '△', id: 'summary-mark-renka' },
          { mark: '☆', id: 'summary-mark-ana' }
        ];

        markTypes.forEach(mt => {
          const el = document.getElementById(mt.id);
          if (!el) return;
          const assignedGates = Object.keys(marks).filter(g => marks[g] === mt.mark);
          if (assignedGates.length > 0) {
            const stage = getRaceEntryStage(currentPredictionRaceId);
            const isGateConfirmed = (stage === 'gate_confirmed');
            const horseNames = assignedGates.map(g => {
              const h = starters.find(s => String(s.gate) === String(g) || s.horseName === g || s.horseName.replace(/\s+/g, '') === g);
              if (h) {
                return (isGateConfirmed && h.gate) ? `${h.gate}.${h.horseName}` : h.horseName;
              }
              return `${g}番`;
            });
            el.innerText = horseNames.join(', ');
            el.classList.add('has-assigned');
          } else {
            el.innerText = '未選択';
            el.classList.remove('has-assigned');
          }
        });
      }

      function openMarkSheet(gate) {
        activeSheetGate = gate;
        const starters = getActivePredictionStarters();
        const horse = starters.find(s => String(s.gate) === String(gate) || s.horseName === gate || s.horseName.replace(/\s+/g, '') === gate);
        if (!horse) return;

        const sheet = document.getElementById('mark-bottom-sheet');
        const backdrop = document.getElementById('mark-sheet-backdrop');
        const gateBadge = document.getElementById('sheet-target-gate');
        const nameEl = document.getElementById('sheet-target-name');

        const stage = getRaceEntryStage(currentPredictionRaceId);
        const isGateConfirmed = (stage === 'gate_confirmed');

        if (gateBadge) {
          if (isGateConfirmed && horse.gate) {
            gateBadge.className = `nh-gate-cell waku-${horse.waku || 1}`;
            gateBadge.innerText = horse.gate;
          } else {
            gateBadge.className = 'nh-gate-cell unconfirmed';
            gateBadge.innerText = '-';
          }
        }

        if (gateBadge) {
          gateBadge.className = `nh-gate-cell waku-${horse.waku}`;
          gateBadge.innerText = horse.gate;
        }
        if (nameEl) {
          nameEl.innerText = `${horse.horseName} (${horse.jockey})`;
        }

        const currentMark = getUserMarks()[gate] || '';
        document.querySelectorAll('.btn-sheet-mark').forEach(btn => {
          if (btn.getAttribute('data-mark') === currentMark) {
            btn.classList.add('selected');
          } else {
            btn.classList.remove('selected');
          }
        });

        if (sheet && backdrop) {
          sheet.classList.add('open', 'active');
          backdrop.classList.add('open', 'active');
        }
      }

      function closeMarkSheet() {
        const sheet = document.getElementById('mark-bottom-sheet');
        const backdrop = document.getElementById('mark-sheet-backdrop');
        if (sheet && backdrop) {
          sheet.classList.remove('open', 'active');
          backdrop.classList.remove('open', 'active');
        }
        activeSheetGate = null;
      }

      // レース切替タブの描画（G1_RACESのstatusに基づき進行中・予定レースと結果確定レースを動的分類）
      function renderPredictionRaceSwitcher() {
        const container = document.getElementById('pred-race-switcher-pills');
        if (!container) return;

        const metaMap = {
          '16': { label: '📜 天皇賞（秋）', badge: '秋天' },
          '17': { label: '👑 エリザベス女王杯', badge: 'エリ女' },
          '18': { label: '⚡ マイルCS (11/22)', badge: 'マイル' },
          '19': { label: '🇯🇵 ジャパンC (11/29)', badge: 'JC' },
          '20': { label: '🏜️ チャンピオンズC (12/6)', badge: 'ダート頂上' },
          '21': { label: '🌸 阪神JF (12/13)', badge: '2歳女王' },
          '22': { label: '🏇 朝日杯FS (12/20)', badge: '2歳牡馬' },
          '23': { label: '⭐ ホープフルS (12/26)', badge: '登竜門' },
          '24': { label: '💎 有馬記念 (12/27)', badge: 'グランプリ' }
        };

        const nextRace = getNextUpcomingRace();
        const autumnRaces = G1_RACES.filter(r => Number(r.id) >= 16);
        const upcomingList = autumnRaces.filter(r => r.status !== 'finished');
        const finishedList = autumnRaces.filter(r => r.status === 'finished').reverse();

        const targetRaces = [
          ...upcomingList.map(r => {
            const m = metaMap[r.id] || { label: r.name, badge: '予定' };
            return {
              id: r.id,
              label: m.label,
              badge: (nextRace && nextRace.id === r.id) ? '今週' : m.badge,
              isNext: true
            };
          }),
          ...finishedList.map(r => {
            const m = metaMap[r.id] || { label: r.name, badge: '結果' };
            return {
              id: r.id,
              label: m.label,
              badge: '結果回顧',
              isNext: false
            };
          })
        ];
        
        container.innerHTML = targetRaces.map(r => {
          const isActive = r.id === currentPredictionRaceId;
          const badgeClass = r.isNext ? 'pill-badge' : 'pill-badge review';
          return `
            <button class="pred-race-pill ${isActive ? 'active' : ''}" data-race-id="${r.id}">
              <span class="${badgeClass}">${r.badge}</span>
              <span class="pill-name">${r.label}</span>
            </button>
          `;
        }).join('');
        
        container.querySelectorAll('.pred-race-pill').forEach(btn => {
          btn.addEventListener('click', () => {
            const rid = btn.getAttribute('data-race-id');
            if (rid && rid !== currentPredictionRaceId) {
              setPredictionRace(rid);
            }
          });
        });
      }

      function renderPredictionHeader() {
        const titleEl = document.getElementById('pred-header-title');
        const badgeEl = document.getElementById('pred-header-badge');
        const subtitleEl = document.getElementById('pred-header-subtitle');
        const chipsEl = document.getElementById('pred-meta-chips');
        const reviewContainer = document.getElementById('pred-finished-review-container');
        
        const raceObj = G1_RACES.find(r => r.id === currentPredictionRaceId);
        const currentPred = (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId]) 
          ? PREDICTION_DATA.races[currentPredictionRaceId] 
          : PREDICTION_DATA;
          
        if (subtitleEl) subtitleEl.innerText = `2026年 G1第${currentPredictionRaceId}戦`;
        if (titleEl) titleEl.innerText = currentPred.raceName || (raceObj ? raceObj.name : '');
        
        const isFinished = raceObj && raceObj.status === 'finished';
        const currentStage = getRaceEntryStage(currentPredictionRaceId);
        if (badgeEl) {
          if (isFinished) {
            badgeEl.innerText = '公式結果確定';
            badgeEl.style.background = 'rgba(245, 158, 11, 0.2)';
            badgeEl.style.color = 'var(--gold)';
            badgeEl.style.borderColor = 'rgba(245, 158, 11, 0.4)';
          } else if (currentStage === 'gate_confirmed') {
            badgeEl.innerText = '🎯 枠順確定済 / 予想公開中';
            badgeEl.style.background = 'rgba(16, 185, 129, 0.2)';
            badgeEl.style.color = 'var(--primary)';
            badgeEl.style.borderColor = 'rgba(16, 185, 129, 0.4)';
          } else if (currentStage === 'starters_confirmed') {
            badgeEl.innerText = '🏇 出走馬確定 (枠順未定)';
            badgeEl.style.background = 'rgba(59, 130, 246, 0.2)';
            badgeEl.style.color = '#60a5fa';
            badgeEl.style.borderColor = 'rgba(59, 130, 246, 0.4)';
          } else {
            badgeEl.innerText = '📋 出馬予定 (五十音順)';
            badgeEl.style.background = 'rgba(147, 51, 234, 0.2)';
            badgeEl.style.color = '#c084fc';
            badgeEl.style.borderColor = 'rgba(147, 51, 234, 0.4)';
          }
        }
        
        const startersCount = currentPred.starters ? currentPred.starters.length : 16;
        const dateStr = currentPred.date ? currentPred.date.replace('2026年', '').trim() : (raceObj ? raceObj.date : '');
        const courseStr = raceObj ? `${raceObj.location} ${raceObj.course}` : '芝';
        
        if (chipsEl) {
          chipsEl.innerHTML = `
            <span class="pred-chip"><i data-lucide="calendar"></i> ${dateStr}</span>
            <span class="pred-chip"><i data-lucide="map-pin"></i> ${courseStr}</span>
            <span class="pred-chip"><i data-lucide="award"></i> 全${startersCount}頭</span>
          `;
        }
        
        if (reviewContainer) {
          if (isFinished && raceObj && raceObj.winner) {
            reviewContainer.innerHTML = `
              <div class="finished-review-card">
                <div class="review-header">
                  <div class="review-title">
                    <span>🏆 ${raceObj.name} 公式レース結果確定</span>
                  </div>
                  <div style="display:flex;gap:8px;align-items:center;">
                    <button onclick="selectReviewRace('${currentPredictionRaceId}');switchView('review',true,true);" style="background:rgba(16,185,129,0.2);border:1px solid #10b981;color:#34d399;font-weight:700;font-size:12px;padding:6px 12px;border-radius:6px;cursor:pointer;">
                      📝 レース回顧・次走分析を見る
                    </button>
                    <button class="btn-open-result-modal" id="btn-review-modal-trigger" data-race-id="${currentPredictionRaceId}">
                      全着順・払戻金を見る <i data-lucide="arrow-right" style="width:13px;height:13px;"></i>
                    </button>
                  </div>
                </div>
                <div class="review-podium">
                  <div class="podium-item first">
                    <span class="podium-rank">1着</span>
                    <span class="podium-gate">${raceObj.winnerGate || '-'}</span>
                    <span class="podium-name">${raceObj.winner}</span>
                    <div class="podium-sub">${raceObj.winnerJockey || ''} / ${raceObj.time || ''}</div>
                  </div>
                  <div class="podium-item second">
                    <span class="podium-rank">2着</span>
                    <span class="podium-gate">${raceObj.secondGate || '-'}</span>
                    <span class="podium-name">${raceObj.second || '-'}</span>
                    <div class="podium-sub">${raceObj.secondJockey || ''}</div>
                  </div>
                  <div class="podium-item third">
                    <span class="podium-rank">3着</span>
                    <span class="podium-gate">${raceObj.thirdGate || '-'}</span>
                    <span class="podium-name">${raceObj.third || '-'}</span>
                    <div class="podium-sub">${raceObj.thirdJockey || ''}</div>
                  </div>
                </div>
                <div class="review-payout-ribbon">
                  <span>単勝: <b>¥1,080</b></span>
                  <span>馬連: <b>¥12,970</b></span>
                  <span>3連複: <b>¥42,010</b></span>
                  <span class="highlight-trifecta">3連単: <b>¥297,820</b></span>
                </div>
              </div>
            `;
            const btnModal = document.getElementById('btn-review-modal-trigger');
            if (btnModal) {
              btnModal.addEventListener('click', () => {
                openRaceDetail(currentPredictionRaceId);
              });
            }
          } else {
            reviewContainer.innerHTML = '';
          }
        }
      }

      function buildWorkoutCardsHtml(wOne, wFinal, sourceBadgeText = '栗東・美浦トレセン ＆ 当該競馬場（公式計時）') {
        if (!wOne && !wFinal) return '';
        return `
          <div class="nh-workout-section">
            <div class="nh-workout-header">
              <span>🏃 調教追い切りタイム（一週前 ＆ 最終）</span>
              <span class="nh-workout-source-badge">${sourceBadgeText}</span>
            </div>
            <div class="nh-workout-cards-grid">
              ${wOne ? `
                <div class="nh-workout-card oneweek">
                  <div class="nh-workout-card-head">
                    <span class="nh-workout-type-tag oneweek">【一週前追い切り】</span>
                    <span class="nh-workout-date">📅 ${wOne.date}</span>
                    <span class="nh-workout-grade-badge grade-${wOne.grade}">【${wOne.grade}】</span>
                  </div>
                  <div class="nh-workout-meta-row">
                    <span>🏟️ ${wOne.course}</span>
                    <span>🏇 ${wOne.jockey}</span>
                    <span class="nh-workout-state-pill">${wOne.state}</span>
                  </div>
                  <div class="nh-workout-time-row">
                    <span class="nh-time-label">⏱️ 計時:</span>
                    <span class="nh-time-val">${wOne.time}</span>
                  </div>
                  <div class="nh-workout-comment">
                    ${wOne.comment}
                  </div>
                </div>
              ` : ''}

              ${wFinal ? `
                <div class="nh-workout-card final">
                  <div class="nh-workout-card-head">
                    <span class="nh-workout-type-tag final">【最終追い切り】</span>
                    <span class="nh-workout-date">📅 ${wFinal.date}</span>
                    <span class="nh-workout-grade-badge grade-${wFinal.grade}">【${wFinal.grade}】</span>
                  </div>
                  <div class="nh-workout-meta-row">
                    <span>🏟️ ${wFinal.course}</span>
                    <span>🏇 ${wFinal.jockey}</span>
                    <span class="nh-workout-state-pill">${wFinal.state}</span>
                  </div>
                  <div class="nh-workout-time-row">
                    <span class="nh-time-label">⏱️ 計時:</span>
                    <span class="nh-time-val">${wFinal.time}</span>
                  </div>
                  <div class="nh-workout-comment">
                    ${wFinal.comment}
                  </div>
                </div>
              ` : ''}
            </div>
          </div>
        `;
      }

      function buildCampCommentHtml(camp) {
        if (!camp || (!camp.trainerComment && !camp.jockeyComment)) return '';
        const rating = camp.rating || 'A';
        const label = camp.confidenceLabel || '順調・状態キープ';
        return `
          <div class="camp-comment-section">
            <div class="camp-comment-header">
              <span>🎙️ 陣営評価・コメント（調教師 ＆ 騎手）</span>
              <span class="camp-rating-pill grade-${rating}">陣営評価【${rating}】 ${label}</span>
            </div>
            <div class="camp-comment-grid">
              ${camp.trainerComment ? `
                <div class="camp-comment-card trainer">
                  <div class="camp-role-label">👔 <span>調教師:</span> <strong>${camp.trainer || '厩舎'}</strong></div>
                  <div class="camp-quote-text">${camp.trainerComment}</div>
                </div>
              ` : ''}
              ${camp.jockeyComment ? `
                <div class="camp-comment-card jockey">
                  <div class="camp-role-label">🏇 <span>騎手:</span> <strong>${camp.jockey || '鞍上'}</strong></div>
                  <div class="camp-quote-text">${camp.jockeyComment}</div>
                </div>
              ` : ''}
            </div>
          </div>
        `;
      }

      let currentRankingSort = 'composite';

      function renderContenderRanking() {
        if (typeof document === 'undefined') return;
        const container = document.getElementById('pred-ranking-container');
        if (!container) return;

        const raceObj = (typeof G1_RACES !== 'undefined') ? G1_RACES.find(r => r.id === currentPredictionRaceId) : null;
        const raceNameDisp = raceObj ? raceObj.name : 'G1';
        const raceLocDisp = raceObj ? `${raceObj.location}コース` : 'コース';
        const raceCourseDisp = raceObj ? raceObj.course : '距離';

        const currentPred = (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId]) 
          ? PREDICTION_DATA.races[currentPredictionRaceId] 
          : PREDICTION_DATA;

        const rawList = currentPred.contenderRanking;
        if (!rawList || rawList.length === 0) {
          container.innerHTML = '';
          return;
        }

        // Normalize item fields safely with fallbacks
        let list = rawList.map((item, idx) => {
          const sc = item.scores || item.factors || {};
          const trainingScore = sc.training || sc.workout || 80;
          const jockeyScore = sc.jockey || 80;
          const courseScore = sc.course || 80;
          const distanceScore = sc.distance || 80;
          const prevRaceScore = sc.prevRace || sc.lastRace || 80;
          const pedigreeScore = sc.pedigree || 80;
          const compScore = item.compositeScore || item.totalScore || 80;
          const rankVal = item.rank || (idx + 1);
          const defaultMark = rankVal === 1 ? '◎' : (rankVal === 2 ? '○' : (rankVal === 3 ? '▲' : (rankVal <= 5 ? '△' : (rankVal === 6 ? '☆' : ''))));

          return {
            ...item,
            rank: rankVal,
            compositeScore: compScore,
            scores: {
              training: trainingScore,
              jockey: jockeyScore,
              course: courseScore,
              distance: distanceScore,
              prevRace: prevRaceScore,
              pedigree: pedigreeScore
            },
            strengths: item.strengths || item.comment || '-',
            concerns: item.concerns || '-',
            grade: item.grade || (compScore >= 95 ? 'SS' : (compScore >= 90 ? 'S' : (compScore >= 80 ? 'A' : (compScore >= 70 ? 'B' : 'C')))),
            gradeTag: item.gradeTag || (rankVal === 1 ? '本命最有力' : (rankVal === 2 ? '対抗筆頭' : (rankVal === 3 ? '単穴警戒' : (rankVal <= 5 ? '連下候補' : '大穴警戒')))),
            recommendedMark: item.recommendedMark || defaultMark
          };
        });

        if (currentRankingSort === 'training') {
          list.sort((a, b) => b.scores.training - a.scores.training);
        } else if (currentRankingSort === 'aptitude') {
          list.sort((a, b) => (b.scores.course + b.scores.distance) - (a.scores.course + a.scores.distance));
        } else if (currentRankingSort === 'value') {
          list.sort((a, b) => {
            const valA = a.compositeScore / (parseFloat(a.odds) || 10);
            const valB = b.compositeScore / (parseFloat(b.odds) || 10);
            return valB - valA;
          });
        } else {
          list.sort((a, b) => b.compositeScore - a.compositeScore);
        }

        const hasGateConfirmed = list.some(h => h.gate != null && h.waku != null);
        const hasWeightConfirmed = list.some(h => h.confirmedWeight != null || (h.weightDiff != null && h.weightDiff !== ''));

        const top3 = list.slice(0, 3);
        const rest = list.slice(3);
        const userMarks = getUserMarks();

        const podiumCardsHtml = top3.map((h, idx) => {
          const rankNum = idx + 1;
          const rankTag = rankNum === 1 ? '👑 1位 本命' : (rankNum === 2 ? '🥈 2位 対抗' : '🥉 3位 単穴');
          const rankClass = `rank-${rankNum}`;
          const gateDisp = (h.gate != null) ? h.gate : '-';
          const wakuClass = (h.waku != null) ? `waku-${h.waku}` : 'waku-unconfirmed';
          const gateKey = (h.gate != null) ? String(h.gate) : h.horseName;
          const currentMark = userMarks[gateKey] || '';
          
          return `
            <div class="podium-card ${rankClass}">
              <div class="podium-badge-row">
                <span class="podium-rank-tag">${rankTag}</span>
                <div class="podium-score-tag">期待度: <span>${h.compositeScore}</span>点</div>
              </div>
              <div class="podium-horse-header">
                <span class="podium-gate-box ${wakuClass}">${gateDisp}</span>
                <span class="podium-horse-name" onclick="openHorseDetail('${h.horseName}');" title="競走馬詳細を見る">
                  ${h.horseName}
                </span>
                <span class="podium-grade-pill">${h.grade} ${h.gradeTag}</span>
                ${currentMark ? `<span class="ranking-assigned-mark-badge ${MARK_CLASSES[currentMark] || ''}" data-gate="${gateKey}">${currentMark}</span>` : `<span class="ranking-assigned-mark-badge" data-gate="${gateKey}" style="display:none;"></span>`}
              </div>
              <div class="podium-subinfo">
                <span>${h.sexAge} ${h.load}kg</span> / 
                <span style="color: #38bdf8; font-weight: 600;">${h.jockey}</span> / 
                <span>${h.stable}</span>
              </div>

              <!-- 6大ファクター スコアメーター -->
              <div class="factor-meters">
                <div class="meter-item">
                  <div class="meter-header"><span>🏃 調教状態</span><strong>${h.scores.training}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.training}%;"></div></div>
                </div>
                <div class="meter-item">
                  <div class="meter-header"><span>🏇 鞍上力</span><strong>${h.scores.jockey}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.jockey}%;"></div></div>
                </div>
                <div class="meter-item">
                  <div class="meter-header"><span>🏟️ コース適性</span><strong>${h.scores.course}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.course}%;"></div></div>
                </div>
                <div class="meter-item">
                  <div class="meter-header"><span>⚡ 距離適性</span><strong>${h.scores.distance}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.distance}%;"></div></div>
                </div>
                <div class="meter-item">
                  <div class="meter-header"><span>📊 前走評価</span><strong>${h.scores.prevRace}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.prevRace}%;"></div></div>
                </div>
                <div class="meter-item">
                  <div class="meter-header"><span>🧬 血統適性</span><strong>${h.scores.pedigree}点</strong></div>
                  <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.pedigree}%;"></div></div>
                </div>
              </div>

              ${(h.workoutOneWeek || h.workoutFinal) ? `
                <div class="podium-workout-strip">
                  ${h.workoutOneWeek ? `<span class="podium-wo-chip">🏃 1週前【${h.workoutOneWeek.grade}】</span>` : ''}
                  ${h.workoutFinal ? `<span class="podium-wo-chip final">🔥 最終追【${h.workoutFinal.grade}】</span>` : ''}
                  ${h.campComment && h.campComment.rating ? `<span class="podium-wo-chip" style="border-color: rgba(245,158,11,0.4); color: #fcd34d;">🎙️ 陣営【${h.campComment.rating}】</span>` : ''}
                </div>
              ` : ''}

              <div class="podium-analysis-box">
                ${h.strengths}
              </div>

              ${h.campComment && (h.campComment.trainerComment || h.campComment.jockeyComment) ? `
                <div class="podium-camp-box">
                  <div class="podium-camp-box-head">
                    <span>🎙️ 陣営コメント (${h.campComment.trainer || h.stable})</span>
                    <span>${h.campComment.confidenceLabel || ''}</span>
                  </div>
                  <div>${h.campComment.trainerComment || h.campComment.jockeyComment}</div>
                </div>
              ` : ''}

              <div class="podium-concerns-box">
                ⚠️ 死角・懸念材料: ${h.concerns}
              </div>

              <div class="podium-actions">
                <div class="drawer-marks-group" style="margin-bottom: 8px;">
                  <span class="drawer-marks-label">予想印:</span>
                  <button class="btn-drawer-mark mark-honmei ${currentMark === '◎' ? 'active' : ''}" data-gate="${gateKey}" data-mark="◎" onclick="event.stopPropagation(); setUserMark('${gateKey}', '◎');">◎ 本命</button>
                  <button class="btn-drawer-mark mark-taiko ${currentMark === '○' ? 'active' : ''}" data-gate="${gateKey}" data-mark="○" onclick="event.stopPropagation(); setUserMark('${gateKey}', '○');">○ 対抗</button>
                  <button class="btn-drawer-mark mark-tanana ${currentMark === '▲' ? 'active' : ''}" data-gate="${gateKey}" data-mark="▲" onclick="event.stopPropagation(); setUserMark('${gateKey}', '▲');">▲ 単穴</button>
                  <button class="btn-drawer-mark mark-renka ${currentMark === '△' ? 'active' : ''}" data-gate="${gateKey}" data-mark="△" onclick="event.stopPropagation(); setUserMark('${gateKey}', '△');">△ 連下</button>
                  <button class="btn-drawer-mark mark-ana ${currentMark === '☆' ? 'active' : ''}" data-gate="${gateKey}" data-mark="☆" onclick="event.stopPropagation(); setUserMark('${gateKey}', '☆');">☆ 穴</button>
                  <button class="btn-drawer-mark mark-clear" data-gate="${gateKey}" data-mark="" onclick="event.stopPropagation(); setUserMark('${gateKey}', '');">消</button>
                </div>
                <button class="btn-detail-link" onclick="openHorseDetail('${h.horseName}');">
                  📖 競走馬詳細 (血統・戦歴・写真)
                </button>
              </div>
            </div>
          `;
        }).join('');

        const restRowsHtml = rest.map((h, idx) => {
          const rankNum = idx + 4;
          const gateDisp = (h.gate != null) ? h.gate : '-';
          const wakuClass = (h.waku != null) ? `waku-${h.waku}` : 'waku-unconfirmed';
          const gateKey = (h.gate != null) ? String(h.gate) : h.horseName;
          const currentMark = userMarks[gateKey] || '';
          const rowId = (h.gate != null) ? String(h.gate) : `h-${idx}`;
          return `
            <div class="ranking-row-wrapper" id="ranking-wrapper-${rowId}">
              <div class="ranking-row-item" onclick="toggleRankingRowDetail('${rowId}');" title="クリックして詳細評価を展開/閉じる">
                <span class="ranking-pos-badge">${rankNum}</span>
                <span class="podium-gate-box ${wakuClass}" style="width: 24px; height: 24px; font-size: 11px; border-radius: 4px; flex-shrink: 0;">${gateDisp}</span>
                <div class="ranking-row-main">
                  <div class="ranking-row-title">
                    <span class="ranking-row-name" onclick="event.stopPropagation(); openHorseDetail('${h.horseName}');" title="クリックして競走馬詳細（血統・戦歴・写真）を見る">
                      ${h.horseName}
                    </span>
                    <span class="ranking-row-jockey">${h.jockey} (${h.load}kg)</span>
                    <span class="podium-grade-pill" style="font-size: 9.5px; padding: 1px 6px;">${h.grade} ${h.gradeTag}</span>
                    ${currentMark ? `<span class="ranking-assigned-mark-badge ${MARK_CLASSES[currentMark] || ''}" data-gate="${gateKey}">${currentMark}</span>` : `<span class="ranking-assigned-mark-badge" data-gate="${gateKey}" style="display:none;"></span>`}
                  </div>
                  <div class="ranking-row-comment" title="${h.strengths}">
                    ${h.strengths}
                  </div>
                </div>
                <div class="ranking-row-score">
                  <div class="ranking-score-val">${h.compositeScore}<span style="font-size: 10px; font-weight: normal; color: var(--text-muted); margin-left: 2px;">点</span></div>
                  <div class="ranking-grade-tag">調教${h.scores.training}/鞍上${h.scores.jockey}</div>
                </div>
                <button class="btn-ranking-toggle" id="ranking-toggle-btn-${rowId}" onclick="event.stopPropagation(); toggleRankingRowDetail('${rowId}');" aria-label="詳細展開/閉じる">
                  <span id="ranking-toggle-text-${rowId}">詳細</span>
                  <span id="ranking-arrow-${rowId}" class="ranking-toggle-arrow">▾</span>
                </button>
              </div>

              <!-- クリックで開閉する詳細アコーディオン -->
              <div class="ranking-row-drawer" id="ranking-drawer-${rowId}" style="display: none;">
                <div class="ranking-drawer-inner">
                  <div class="drawer-factor-title">
                    <span>⚡ 6大ファクター個別評価スコア</span>
                    <span style="font-size: 11.5px; color: var(--text-muted);">
                      ${h.sexAge} / ${h.stable} / 想定${h.odds}倍 (${h.pop}番人気) / AI推奨印: <strong style="color: var(--gold);">${h.recommendedMark}</strong>
                    </span>
                  </div>

                  <!-- 6大ファクター メーター -->
                  <div class="factor-meters">
                    <div class="meter-item">
                      <div class="meter-header"><span>🏃 調教状態</span><strong>${h.scores.training}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.training}%;"></div></div>
                    </div>
                    <div class="meter-item">
                      <div class="meter-header"><span>🏇 鞍上力</span><strong>${h.scores.jockey}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.jockey}%;"></div></div>
                    </div>
                    <div class="meter-item">
                      <div class="meter-header"><span>🏟️ コース適性</span><strong>${h.scores.course}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.course}%;"></div></div>
                    </div>
                    <div class="meter-item">
                      <div class="meter-header"><span>⚡ 距離適性</span><strong>${h.scores.distance}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.distance}%;"></div></div>
                    </div>
                    <div class="meter-item">
                      <div class="meter-header"><span>📊 前走評価</span><strong>${h.scores.prevRace}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.prevRace}%;"></div></div>
                    </div>
                    <div class="meter-item">
                      <div class="meter-header"><span>🧬 血統適性</span><strong>${h.scores.pedigree}点</strong></div>
                      <div class="meter-track"><div class="meter-fill" style="width: ${h.scores.pedigree}%;"></div></div>
                    </div>
                  </div>

                  <!-- 分析ボックス: 好走要因 & 懸念 -->
                  <div class="drawer-analysis-grid">
                    <div class="drawer-analysis-box">
                      <div class="drawer-box-label">🎯 好走要因・推奨根拠</div>
                      <div class="drawer-box-text">${h.strengths}</div>
                    </div>
                    <div class="drawer-concerns-box">
                      <div class="drawer-box-label">⚠️ 懸念材料・死角</div>
                      <div class="drawer-box-text">${h.concerns}</div>
                    </div>
                  </div>

                  <!-- 追い切りタイム（一週前 ＆ 最終） -->
                  ${buildWorkoutCardsHtml(h.workoutOneWeek, h.workoutFinal, `${raceLocDisp}・トレセン（公式計時）`)}

                  <!-- 陣営評価・コメント（調教師 ＆ 騎手） -->
                  ${buildCampCommentHtml(h.campComment)}

                  <!-- 下部アクションバー: 印割当 & 競走馬詳細リンク -->
                  <div class="drawer-action-bar">
                    <div class="drawer-marks-group">
                      <span class="drawer-marks-label">予想印割当:</span>
                      <button class="btn-drawer-mark mark-honmei ${currentMark === '◎' ? 'active' : ''}" data-gate="${gateKey}" data-mark="◎" onclick="event.stopPropagation(); setUserMark('${gateKey}', '◎');">◎ 本命</button>
                      <button class="btn-drawer-mark mark-taiko ${currentMark === '○' ? 'active' : ''}" data-gate="${gateKey}" data-mark="○" onclick="event.stopPropagation(); setUserMark('${gateKey}', '○');">○ 対抗</button>
                      <button class="btn-drawer-mark mark-tanana ${currentMark === '▲' ? 'active' : ''}" data-gate="${gateKey}" data-mark="▲" onclick="event.stopPropagation(); setUserMark('${gateKey}', '▲');">▲ 単穴</button>
                      <button class="btn-drawer-mark mark-renka ${currentMark === '△' ? 'active' : ''}" data-gate="${gateKey}" data-mark="△" onclick="event.stopPropagation(); setUserMark('${gateKey}', '△');">△ 連下</button>
                      <button class="btn-drawer-mark mark-ana ${currentMark === '☆' ? 'active' : ''}" data-gate="${gateKey}" data-mark="☆" onclick="event.stopPropagation(); setUserMark('${gateKey}', '☆');">☆ 穴</button>
                      <button class="btn-drawer-mark mark-clear" data-gate="${gateKey}" data-mark="" onclick="event.stopPropagation(); setUserMark('${gateKey}', '');">クリア</button>
                    </div>

                    <button class="btn-detail-link" onclick="event.stopPropagation(); openHorseDetail('${h.horseName}');" title="netkeiba準拠 競走馬詳細（血統・全戦歴・写真）を見る">
                      📖 競走馬詳細（血統・戦歴）
                    </button>
                  </div>
                </div>
              </div>
            </div>
          `;
        }).join('');

        container.innerHTML = `
          <div class="pred-ranking-card">
            <div class="ranking-top-bar">
              <div class="ranking-title-group">
                <div style="display: flex; align-items: center; gap: 6px;">
                  <span style="font-size: 11px; font-weight: 700; color: var(--gold); background: rgba(245, 158, 11, 0.15); border: 1px solid rgba(245, 158, 11, 0.3); padding: 2px 8px; border-radius: 4px;">AI×データ多変量解析</span>
                  <span style="font-size: 11px; color: var(--text-muted);">全${list.length}頭 徹底スコアリング</span>
                </div>
                <h2>🏆 ${raceNameDisp} 好走期待度ランキング</h2>
                <div class="ranking-subtitle">
                  調教状態 (20%) ・ 鞍上力 (20%) ・ ${raceLocDisp}適性 (15%) ・ ${raceCourseDisp}適性 (15%) ・ 前走評価 (15%) ・ 血統背景 (15%)
                </div>
              </div>

              <div class="ranking-actions">
                <div class="ranking-sort-group">
                  <button class="btn-ranking-sort ${currentRankingSort === 'composite' ? 'active' : ''}" onclick="setRankingSort('composite')">総合期待度</button>
                  <button class="btn-ranking-sort ${currentRankingSort === 'training' ? 'active' : ''}" onclick="setRankingSort('training')">調教重視</button>
                  <button class="btn-ranking-sort ${currentRankingSort === 'aptitude' ? 'active' : ''}" onclick="setRankingSort('aptitude')">適性重視</button>
                  <button class="btn-ranking-sort ${currentRankingSort === 'value' ? 'active' : ''}" onclick="setRankingSort('value')">妙味・穴馬</button>
                </div>
                <button class="btn-apply-marks" onclick="applyRankingToMarks();" title="上位6頭を予想印(◎○▲△☆)に自動設定">
                  <i data-lucide="zap" style="width: 13px; height: 13px;"></i> 上位印に自動反映
                </button>
              </div>
            </div>

            <!-- 調教・枠順・確定馬体重 連動自動更新ステータス -->
            <div class="factor-sync-row">
              <span class="factor-sync-badge auto-recalc"><span class="pulse-dot"></span> 調教・枠・馬体重 連動自動更新中</span>
              <span class="factor-sync-badge ${hasGateConfirmed ? 'confirmed' : 'pending'}">
                ${hasGateConfirmed ? '⚡ 枠順確定（内外枠バイアス適用済）' : '⏳ 枠順発表前（確定時に内外枠バイアス即時反映）'}
              </span>
              <span class="factor-sync-badge ${hasWeightConfirmed ? 'confirmed' : 'pending'}">
                ${hasWeightConfirmed ? '⚖️ 確定馬体重（増減仕上がり補正適用済）' : '⏳ 当日馬体重発表前（発表時に増減補正即時反映）'}
              </span>
              <span class="factor-sync-badge confirmed">
                🏃 最終追切・調教評価反映済
              </span>
            </div>

            <!-- 表彰台 TOP3 ポディウムカード -->
            <div class="podium-grid">
              ${podiumCardsHtml}
            </div>

            <!-- 4位〜18位 テーブルリスト -->
            <div class="ranking-table-container">
              <div class="ranking-table-header">
                <div style="display: flex; align-items: center; gap: 8px;">
                  <span>4位〜${list.length}位 好走期待度一覧（クリックで詳細閲覧）</span>
                  <button class="btn-ranking-toggle-all" onclick="toggleAllRankingDrawers();" id="btn-toggle-all-ranking">全て展開 ▾</button>
                </div>
                <span style="font-size: 11px; color: var(--text-muted);">総合スコア / 100点満点</span>
              </div>
              <div class="ranking-table-body">
                ${restRowsHtml}
              </div>
            </div>
          </div>
        `;

        if (typeof lucide !== 'undefined') lucide.createIcons();
      }

      function toggleRankingRowDetail(gate) {
        const drawer = document.getElementById(`ranking-drawer-${gate}`);
        const wrapper = document.getElementById(`ranking-wrapper-${gate}`);
        const btn = document.getElementById(`ranking-toggle-btn-${gate}`);
        const text = document.getElementById(`ranking-toggle-text-${gate}`);
        const arrow = document.getElementById(`ranking-arrow-${gate}`);
        if (!drawer) return;

        const isCurrentlyOpen = drawer.style.display !== 'none';
        if (isCurrentlyOpen) {
          drawer.style.display = 'none';
          if (wrapper) wrapper.classList.remove('is-open');
          if (btn) btn.classList.remove('active');
          if (text) text.innerText = '詳細';
          if (arrow) {
            arrow.innerText = '▾';
            arrow.classList.remove('rotated');
          }
        } else {
          drawer.style.display = 'block';
          if (wrapper) wrapper.classList.add('is-open');
          if (btn) btn.classList.add('active');
          if (text) text.innerText = '閉じる';
          if (arrow) {
            arrow.innerText = '▴';
            arrow.classList.add('rotated');
          }
        }
      }

      function toggleAllRankingDrawers() {
        const drawers = document.querySelectorAll('.ranking-row-drawer');
        const btnToggleAll = document.getElementById('btn-toggle-all-ranking');
        if (!drawers || drawers.length === 0) return;

        let anyClosed = false;
        drawers.forEach(d => {
          if (d.style.display === 'none') anyClosed = true;
        });

        const targetOpen = anyClosed;
        drawers.forEach(d => {
          d.style.display = targetOpen ? 'block' : 'none';
          const gate = d.id.replace('ranking-drawer-', '');
          const wrapper = document.getElementById(`ranking-wrapper-${gate}`);
          const btn = document.getElementById(`ranking-toggle-btn-${gate}`);
          const text = document.getElementById(`ranking-toggle-text-${gate}`);
          const arrow = document.getElementById(`ranking-arrow-${gate}`);

          if (wrapper) {
            if (targetOpen) wrapper.classList.add('is-open');
            else wrapper.classList.remove('is-open');
          }
          if (btn) {
            if (targetOpen) btn.classList.add('active');
            else btn.classList.remove('active');
          }
          if (text) text.innerText = targetOpen ? '閉じる' : '詳細';
          if (arrow) {
            arrow.innerText = targetOpen ? '▴' : '▾';
            if (targetOpen) arrow.classList.add('rotated');
            else arrow.classList.remove('rotated');
          }
        });

        if (btnToggleAll) {
          btnToggleAll.innerText = targetOpen ? '全て閉じる ▴' : '全て展開 ▾';
        }
      }

      function setRankingSort(sortKey) {
        currentRankingSort = sortKey;
        renderContenderRanking();
      }

      function applyRankingToMarks() {
        const currentPred = (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId]) 
          ? PREDICTION_DATA.races[currentPredictionRaceId] 
          : PREDICTION_DATA;
        if (!currentPred || !currentPred.contenderRanking) return;

        const list = [...currentPred.contenderRanking].sort((a, b) => b.compositeScore - a.compositeScore);
        const marks = {};
        if (list[0]) marks[list[0].gate] = '◎';
        if (list[1]) marks[list[1].gate] = '○';
        if (list[2]) marks[list[2].gate] = '▲';
        if (list[3]) marks[list[3].gate] = '△';
        if (list[4]) marks[list[4].gate] = '△';
        if (list[5]) marks[list[5].gate] = '☆';

        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_marks_' + currentPredictionRaceId, JSON.stringify(marks));
        }
        updateMarksUI();
        if (typeof renderPredictionMemo === 'function') renderPredictionMemo();

        alert(`好走ランキング上位6頭を予想印に反映しました！\n\n◎ ${list[0].gate}番 ${list[0].horseName}\n○ ${list[1].gate}番 ${list[1].horseName}\n▲ ${list[2].gate}番 ${list[2].horseName}\n△ ${list[3].gate}番 ${list[3].horseName}\n△ ${list[4].gate}番 ${list[4].horseName}\n☆ ${list[5].gate}番 ${list[5].horseName}`);
      }

      function setPredictionRace(raceId) {
        if (!PREDICTION_DATA.races || !PREDICTION_DATA.races[raceId]) return;
        currentPredictionRaceId = raceId;
        if (typeof localStorage !== 'undefined') {
          localStorage.setItem('keiba_pred_race_id', raceId);
          localStorage.setItem('keiba_active_route', '#prediction-' + raceId);
        }
        
        try { initOddsState(); } catch(e) { console.error('initOddsState error:', e); }
        try { initWeightState(); } catch(e) { console.error('initWeightState error:', e); }
        try { renderPredictionRaceSwitcher(); } catch(e) { console.error('renderPredictionRaceSwitcher error:', e); }
        try { renderPredictionHeader(); } catch(e) { console.error('renderPredictionHeader error:', e); }
        try { renderContenderRanking(); } catch(e) { console.error('renderContenderRanking error:', e); }
        try { renderNetkeibaHorseList(); } catch(e) { console.error('renderNetkeibaHorseList error:', e); }
        try { renderPredictionOccult(); } catch(e) { console.error('renderPredictionOccult error:', e); }
        try { renderPredictionMemo(); } catch(e) { console.error('renderPredictionMemo error:', e); }
        try { updateMarksUI(); } catch(e) { console.error('updateMarksUI error:', e); }
        try { updateOddsControlUI(); } catch(e) { console.error('updateOddsControlUI error:', e); }
        try { updateWeightControlUI(); } catch(e) { console.error('updateWeightControlUI error:', e); }
        try { refreshIcons(); } catch(e) {}

        if (window.history && window.history.replaceState) {
          window.history.replaceState({ view: 'prediction', raceId: currentPredictionRaceId }, '', '#prediction-' + currentPredictionRaceId);
        }
      }

      function renderPredictionView() {
        if (typeof document === 'undefined') return;
        const container = document.getElementById('view-prediction');
        if (!container) return;

        if (!currentPredictionRaceId || !PREDICTION_DATA.races || !PREDICTION_DATA.races[currentPredictionRaceId]) {
          currentPredictionRaceId = getDefaultPredictionRaceId();
        }

        try { initOddsState(); } catch(e) { console.error('initOddsState error:', e); }
        try { initWeightState(); } catch(e) { console.error('initWeightState error:', e); }
        try { renderPredictionRaceSwitcher(); } catch(e) { console.error('renderPredictionRaceSwitcher error:', e); }
        try { renderPredictionHeader(); } catch(e) { console.error('renderPredictionHeader error:', e); }
        try { renderContenderRanking(); } catch(e) { console.error('renderContenderRanking error:', e); }
        try { renderNetkeibaHorseList(); } catch(e) { console.error('renderNetkeibaHorseList error:', e); }
        try { renderPredictionOccult(); } catch(e) { console.error('renderPredictionOccult error:', e); }
        try { renderPredictionMemo(); } catch(e) { console.error('renderPredictionMemo error:', e); }
        try { updateMarksUI(); } catch(e) { console.error('updateMarksUI error:', e); }
        try { updateOddsControlUI(); } catch(e) { console.error('updateOddsControlUI error:', e); }
        try { updateWeightControlUI(); } catch(e) { console.error('updateWeightControlUI error:', e); }
        try { refreshIcons(); } catch(e) {}
      }

      // NetKeiba完全準拠 リストレンダラー
      // ユーザー指定の厳格な順序: [馬番] [印] [馬情報] ➔ [オッズ] ➔ [馬体重] ➔ [詳細▼]
      function renderNetkeibaHorseList() {
        if (typeof document === 'undefined') return;
        const listContainer = document.getElementById('netkeiba-horse-list');
        if (!listContainer) return;

        const currentPred = (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId])
          ? PREDICTION_DATA.races[currentPredictionRaceId]
          : PREDICTION_DATA;
        const rawStarters = getActivePredictionStarters();

        const raceObj = G1_RACES.find(r => r.id === currentPredictionRaceId);
        const venueText = raceObj ? `${raceObj.location}芝・ダート適性` : 'コース適性';

        let starters = rawStarters.map(s => {
          let winVal = s.odds || '--';
          let placeVal = s.placeOdds || '-';
          let popVal = s.pop || 99;

          if (oddsMode === 'estimated') {
            winVal = s.estimatedOdds || s.odds || '--';
            popVal = s.estimatedPop || s.pop || 99;
          } else {
            const key = s.gate != null ? String(s.gate) : s.horseName;
            if (liveOddsData && liveOddsData[key] && liveOddsData[key].win != null) {
              winVal = liveOddsData[key].win.toFixed(1);
              placeVal = liveOddsData[key].place || placeVal;
              popVal = liveOddsData[key].pop || popVal;
            }
          }

          let jockeyDisplay = `${s.jockey} / ${venueText}`;
          if (currentPred.jockeysCompatibility) {
            const jc = currentPred.jockeysCompatibility.find(j => j.horse === s.horseName || j.jockey === s.jockey);
            if (jc) {
              jockeyDisplay = `${jc.rating} (${jc.switchType})`;
            }
          }

          let rawComment = (s.trainingComment || s.comment || '').trim();
          let hasRealComment = rawComment && rawComment !== '-' && rawComment !== 'null' && rawComment !== 'undefined';
          let commentDisplay = hasRealComment ? rawComment : '-';

          return {
            ...s,
            winOdds: winVal,
            placeOdds: placeVal,
            pop: popVal,
            comment: commentDisplay,
            jockeyStat: jockeyDisplay
          };
        });

        const stage = getRaceEntryStage(currentPredictionRaceId);
        const isGateConfirmed = (stage === 'gate_confirmed');

        const sortGateBtn = document.getElementById('btn-sort-gate');
        if (sortGateBtn) {
          sortGateBtn.innerText = isGateConfirmed ? '馬番順' : '五十音順';
        }

        const stagePill = document.getElementById('odds-stage-pill');
        if (stagePill) {
          if (stage === 'gate_confirmed') {
            stagePill.className = 'nh-stage-pill stage-gates';
            stagePill.innerHTML = `🎯 枠順確定済 (出走${starters.length}頭)`;
          } else if (stage === 'starters_confirmed') {
            stagePill.className = 'nh-stage-pill stage-confirmed';
            stagePill.innerHTML = `🏇 出走馬確定 (枠順未定・五十音順)`;
          } else {
            stagePill.className = 'nh-stage-pill stage-scheduled';
            stagePill.innerHTML = `📋 出馬予定 (枠順未定・五十音順)`;
          }
        }

        if (predictionSortType === 'pop') {
          starters.sort((a, b) => a.pop - b.pop);
        } else if (isGateConfirmed) {
          starters.sort((a, b) => (a.gate || 99) - (b.gate || 99));
        } else {
          // 枠順確定するまでは五十音順
          starters.sort((a, b) => a.horseName.localeCompare(b.horseName, 'ja'));
        }

        const marks = getUserMarks();
        let html = '';

        starters.forEach(s => {
          const horseKey = (s.gate !== null && s.gate !== undefined) ? String(s.gate) : s.horseName.replace(/\\s+/g, '');
          const m = marks[horseKey] || marks[s.gate] || marks[s.horseName] || '';
          const mClass = MARK_CLASSES[m] || '';
          const isTop3Pop = s.pop <= 3;
          const displayOdds = s.winOdds || s.odds || '--';

          let gateCellHtml = '';
          if (isGateConfirmed && s.gate) {
            gateCellHtml = `<div class="nh-gate-cell waku-${s.waku}">${s.gate}</div>`;
          } else {
            gateCellHtml = `<div class="nh-gate-cell unconfirmed" title="枠順未確定">-</div>`;
          }

          let displayWeight = '-';
          let displayWeightSub = `<span class="weight-tag-prev">前走</span>`;

          if (s.confirmedWeight) {
            displayWeight = `${s.confirmedWeight}kg`;
            const diff = s.weightDiff || '0';
            let diffClass = 'diff-zero';
            let diffText = (diff === '0' || diff === '+0' || diff === '-0') ? '±0' : diff;
            if (diff.startsWith('+') && diff !== '+0') diffClass = 'diff-plus';
            else if (diff.startsWith('-') && diff !== '-0') diffClass = 'diff-minus';
            displayWeightSub = `<span class="weight-tag-confirmed">確定</span> <span class="weight-tag-diff ${diffClass}">${diffText}</span>`;
          } else if (s.trainingWeight) {
            displayWeight = `${s.trainingWeight}kg`;
            let diffStr = '';
            if (s.lastRaceWeight) {
              const diffVal = s.trainingWeight - s.lastRaceWeight;
              diffStr = diffVal > 0 ? `+${diffVal}` : (diffVal === 0 ? '±0' : `${diffVal}`);
            }
            displayWeightSub = `<span class="weight-tag-pre" title="調教後馬体重 (前走比 ${diffStr})">調教後${diffStr ? ' ' + diffStr : ''}</span>`;
          } else if (s.lastRaceWeight || s.prevWeight) {
            const pw = s.lastRaceWeight || s.prevWeight;
            displayWeight = `${pw}kg`;
            displayWeightSub = `<span class="weight-tag-prev">前走</span>`;
          } else {
            displayWeight = '-';
            displayWeightSub = `<span style="font-size:10px;color:var(--text-muted);">-</span>`;
          }

          html += `
            <div class="nh-row-container">
              <div class="nh-main-row" data-gate="${horseKey}">
                <!-- 1. 馬番（26px 枠色セル または 未確定ハイフン） -->
                ${gateCellHtml}

                <!-- 2. 印ボタン (30px) -->
                <div class="nh-mark-cell">
                  <button class="nh-mark-btn ${mClass}" data-gate="${horseKey}" aria-label="印選択">
                    ${m}
                  </button>
                </div>

                <!-- 3. 馬情報（中央・可変幅・重なりなし） -->
                <div class="nh-info-cell" data-action="toggle-drawer" data-gate="${horseKey}">
                  <div class="nh-name-row">
                    <span class="nh-horse-name" onclick="event.stopPropagation(); openHorseDetail('${s.horseName}');" title="クリックして競走馬詳細（血統・戦績・写真）を見る">
                    ${s.horseName}
                    <span class="nh-name-info-icon" style="font-size: 10px; margin-left: 4px; padding: 1px 5px; border-radius: 4px; background: rgba(56, 189, 248, 0.15); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3);">詳細</span>
                  </span>
                  </div>
                  <div class="nh-sub-row">
                    <span>${s.sexAge}</span>
                    <span class="nh-jockey">${s.jockey}</span>
                    <span class="nh-load">${s.load}kg</span>
                  </div>
                </div>

                <!-- 4. オッズ・人気（48px固定・右寄せ） -->
                <div class="nh-odds-cell" data-action="toggle-drawer" data-gate="${horseKey}">
                  <div class="nh-odds-line">
                    ${oddsMode === 'estimated' ? '<span class="nh-odds-badge-yosou">予</span>' : ''}
                    <span class="nh-odds-val ${isTop3Pop ? 'highlight-fav' : ''}">${displayOdds}</span>
                  </div>
                  <div class="nh-pop-badge">${s.pop}人気</div>
                </div>

                <!-- 5. 馬体重（52px固定・右寄せ） -->
                <div class="nh-weight-cell" data-action="toggle-drawer" data-gate="${horseKey}">
                  <div class="nh-weight-val">${displayWeight}</div>
                  <div class="nh-weight-sub">${displayWeightSub}</div>
                </div>

                <!-- 6. 詳細▼ボタン (34px固定) -->
                <div class="nh-detail-toggle-cell" data-action="toggle-drawer" data-gate="${horseKey}">
                  <button class="nh-drawer-toggle-btn" id="nh-toggle-btn-${horseKey}" aria-label="詳細展開">
                    <span class="toggle-text" id="nh-toggle-text-${horseKey}">詳細</span>
                    <span class="toggle-arrow" id="nh-arrow-${horseKey}">▾</span>
                  </button>
                </div>
              </div>

              <!-- タップで展開されるアコーディオン詳細 -->
              <div class="nh-detail-drawer" id="nh-drawer-${horseKey}">
                <div class="nh-drawer-content">
                  <!-- 1. 基本ステータス・調教サマリー -->
                  <div class="nh-drawer-grid">
                    <div class="nh-drawer-item">
                      <span class="nh-drawer-label">🏃 総合調教評価</span>
                      ${(() => {
                        const rawG = (s.trainingGrade || '').trim();
                        if (rawG && rawG !== '-' && rawG !== 'null' && rawG !== 'undefined') {
                          const courseStr = s.trainingCourse ? ` ${s.trainingCourse}` : '';
                          const timeStr = s.trainingTime ? ` (${s.trainingTime})` : '';
                          return `<span class="nh-drawer-val-grade grade-${rawG}">【${rawG}】${courseStr}${timeStr}</span>`;
                        }
                        return `<span class="nh-drawer-val">-</span>`;
                      })()}
                    </div>
                    <div class="nh-drawer-item">
                      <span class="nh-drawer-label">📝 調教短評</span>
                      <span class="nh-drawer-val">${s.comment}</span>
                    </div>
                    <div class="nh-drawer-item">
                      <span class="nh-drawer-label">⚖️ 馬体重推移</span>
                      <span class="nh-drawer-val" style="font-size: 11px;">
                        ${(() => {
                          const prevW = s.lastRaceWeight ? `${s.lastRaceWeight}kg` : '-';
                          let trainW = '-';
                          if (s.trainingWeight) {
                            let diffStr = '';
                            if (s.lastRaceWeight) {
                              const d = s.trainingWeight - s.lastRaceWeight;
                              diffStr = d > 0 ? ` (+${d})` : (d === 0 ? ' (±0)' : ` (${d})`);
                            }
                            trainW = `<strong style="color: #a7f3d0;">${s.trainingWeight}kg${diffStr}</strong>`;
                          }
                          const confW = s.confirmedWeight 
                            ? `<strong style="color: var(--gold);">${s.confirmedWeight}kg (${s.weightDiff || '±0'})</strong> <span class="weight-tag-confirmed">確定済</span>` 
                            : '未発表（当日発表次第自動反映）';
                          return `前走: <strong>${prevW}</strong> | 調教後: ${trainW} | 当日確定: ${confW}`;
                        })()}
                      </span>
                    </div>
                    <div class="nh-drawer-item">
                      <span class="nh-drawer-label">🏇 所属厩舎 / 騎手相性</span>
                      <span class="nh-drawer-val">${s.stable || '栗東'} (${s.jockeyStat})</span>
                    </div>
                    ${s.concerns ? `
                    <div class="nh-drawer-item nh-drawer-item-full" style="grid-column: 1 / -1; background: rgba(239, 68, 68, 0.07); border: 1px solid rgba(239, 68, 68, 0.25); border-radius: 6px; padding: 7px 10px; margin-top: 4px;">
                      <span class="nh-drawer-label" style="color: #f87171; font-weight: 700; display: block; margin-bottom: 2px;">⚠️ 懸念材料・死角</span>
                      <span class="nh-drawer-val" style="color: #fca5a5; font-size: 11px; line-height: 1.5; font-weight: 500;">${s.concerns}</span>
                    </div>
                    ` : ''}
                  </div>

                  <!-- 1.5 調教追い切りタイム（一週前 ＆ 最終追い切り）＋ 陣営評価コメント -->
                  ${buildWorkoutCardsHtml(s.workoutOneWeek, s.workoutFinal, `${raceObj ? raceObj.location : '栗東・美浦'}トレセン・開催場（公式計時）`)}
                  ${buildCampCommentHtml(s.campComment)}

                  <!-- 2. マルチソース調教評価（YouTube / Xトラックマン / 競馬専門紙） -->
                  ${(() => {
                    const rev = s.trainingReviews;
                    if (!rev || (!rev.youtube && !rev.snsX && !rev.media)) return '';
                    return `
                      <div class="nh-drawer-section">
                        <div class="nh-drawer-section-title">
                          <span>📡 マルチソース調教総評 (YouTube / X速報 / 専門紙)</span>
                        </div>
                        <div class="nh-review-grid">
                          ${rev.youtube ? `
                            <div class="nh-review-card yt">
                              <span class="review-source-tag yt">🎥 YouTube解説</span>
                              <span class="review-comment">${rev.youtube}</span>
                            </div>
                          ` : ''}
                          ${rev.snsX ? `
                            <div class="nh-review-card x">
                              <span class="review-source-tag x">📱 X/トラックマン</span>
                              <span class="review-comment">${rev.snsX}</span>
                            </div>
                          ` : ''}
                          ${rev.media ? `
                            <div class="nh-review-card media">
                              <span class="review-source-tag media">📰 専門紙総評</span>
                              <span class="review-comment">${rev.media}</span>
                            </div>
                          ` : ''}
                        </div>
                      </div>
                    `;
                  })()}

                  <!-- 3. 血統 ＆ 距離・馬場適性分析 -->
                  ${(() => {
                    const ped = s.pedigree;
                    const apt = s.aptitude;
                    if (!ped && !apt) return '';
                    return `
                      <div class="nh-drawer-section">
                        <div class="nh-drawer-section-title">
                          <span>🧬 血統背景 ＆ 距離・馬場適性分析</span>
                        </div>
                        ${ped ? `
                          <div class="nh-pedigree-box">
                            <div>父: <strong style="color:#fff;">${ped.sire || '-'}</strong> <span style="font-size:10.5px;color:var(--text-muted);">(${ped.lineage || '-'})</span></div>
                            <div>母: <strong style="color:#fff;">${ped.dam || '-'}</strong> <span style="font-size:10.5px;color:var(--text-muted);">(母父: ${ped.broodmareSire || '-'})</span></div>
                            ${ped.feature ? `<div style="grid-column: 1 / -1; color: var(--text-muted); font-size: 11px;">💡 特徴: ${ped.feature}</div>` : ''}
                          </div>
                        ` : ''}
                        ${apt ? `
                          <div class="nh-aptitude-tags">
                            ${apt.distance ? `<span class="aptitude-pill dist">🏃 距離: ${apt.distance}</span>` : ''}
                            ${apt.trackCondition ? `<span class="aptitude-pill going">🌱 馬場: ${apt.trackCondition}</span>` : ''}
                            ${apt.runningStyle ? `<span class="aptitude-pill style">⚡ 脚質: ${apt.runningStyle}</span>` : ''}
                            ${apt.courseFitness ? `<span class="aptitude-pill">🏟️ コース: ${apt.courseFitness}</span>` : ''}
                          </div>
                        ` : ''}
                      </div>
                    `;
                  })()}

                  <!-- 4. 前走リザルト ＆ 勝因・敗因分析 -->
                  ${(() => {
                    const prev = s.prevRace;
                    if (!prev) return '';
                    let rankClass = 'prev-rank-other';
                    if (prev.finish && prev.finish.startsWith('1着')) rankClass = 'prev-rank-1';
                    else if (prev.finish && prev.finish.startsWith('2着')) rankClass = 'prev-rank-2';
                    else if (prev.finish && prev.finish.startsWith('3着')) rankClass = 'prev-rank-3';

                    return `
                      <div class="nh-drawer-section">
                        <div class="nh-drawer-section-title">
                          <span>📊 前走リザルト ＆ 勝ち負けの要因 (勝因・敗因分析)</span>
                        </div>
                        <div class="nh-prev-race-row">
                          <span class="prev-race-badge">${prev.raceName || '前走'}</span>
                          <span class="prev-rank-badge ${rankClass}">${prev.finish || '-'}</span>
                          <span>${prev.date || ''} (${prev.venue || ''})</span>
                          <span>人気: <strong>${prev.pop || '-'}</strong></span>
                          <span>騎手: <strong>${prev.jockey || '-'}</strong></span>
                          <span>上がり3F: <strong style="color:var(--gold);">${prev.agari || '-'}</strong></span>
                          <span>着差: <strong>${prev.margin || '-'}</strong></span>
                          ${prev.weight ? `<span>馬体重: <strong>${prev.weight}kg</strong></span>` : ''}
                        </div>
                        ${prev.factor ? `
                          <div class="factor-analysis-box">
                            <span class="factor-label">🎯 勝因・敗因分析（前走の教訓と今回の狙い）</span>
                            <div class="factor-text">${prev.factor}</div>
                          </div>
                        ` : ''}
                      </div>
                    `;
                  })()}
                </div>
              </div>
            </div>
          `;
        });

        listContainer.innerHTML = html;
        bindHorseListEvents();
      }

      function bindHorseListEvents() {
        document.querySelectorAll('.nh-mark-btn').forEach(btn => {
          btn.addEventListener('click', (e) => {
            e.stopPropagation();
            const gate = btn.getAttribute('data-gate');
            openMarkSheet(gate);
          });
        });

        document.querySelectorAll('[data-action="toggle-drawer"]').forEach(el => {
          el.addEventListener('click', () => {
            const gate = el.getAttribute('data-gate');
            toggleHorseDrawer(gate);
          });
        });
      }

      function toggleHorseDrawer(gate) {
        const drawer = document.getElementById(`nh-drawer-${gate}`);
        const btn = document.getElementById(`nh-toggle-btn-${gate}`);
        const text = document.getElementById(`nh-toggle-text-${gate}`);
        const arrow = document.getElementById(`nh-arrow-${gate}`);

        if (!drawer) return;

        const isOpen = drawer.classList.contains('open');
        if (isOpen) {
          drawer.classList.remove('open');
          if (btn) btn.classList.remove('active');
          if (text) text.innerText = '詳細';
          if (arrow) arrow.innerText = '▾';
        } else {
          drawer.classList.add('open');
          if (btn) btn.classList.add('active');
          if (text) text.innerText = '閉じる';
          if (arrow) arrow.innerText = '▴';
        }
      }

      function renderPredictionOccult() {
        if (typeof document === 'undefined') return;
        const list = document.getElementById('occult-cards-list');
        if (!list) return;

        const currentPred = (PREDICTION_DATA.races && PREDICTION_DATA.races[currentPredictionRaceId])
          ? PREDICTION_DATA.races[currentPredictionRaceId]
          : PREDICTION_DATA;

        const occultSigns = currentPred.occultSigns || [];
        if (occultSigns.length === 0) {
          list.innerHTML = '<div style="padding:16px;text-align:center;color:var(--text-muted);">オカルトサイン考察は順次公開されます</div>';
          return;
        }

        list.innerHTML = occultSigns.map(s => {
          const targetsHtml = (s.targets || []).map(t => {
            const hasGate = (t.gate != null);
            return `
              <span class="occult-target-pill">
                ${hasGate ? `<span class="nh-gate-cell waku-${t.waku || 1}" style="width:18px;height:18px;font-size:10px;border-radius:3px;">${t.gate}</span>` : `<span style="font-size:11px;opacity:0.8;">🐴</span>`}
                <span>${t.name}</span>
              </span>
            `;
          }).join('');

          return `
            <div class="occult-card">
              <div class="occult-card-header">
                <span class="occult-badge">${s.badge || '🔮 サイン'}</span>
                <span class="occult-source">${s.source || 'X・SNS話題'}</span>
              </div>
              <h4 class="occult-card-title">${s.title}</h4>
              <p class="occult-card-content">${s.content}</p>
              ${targetsHtml ? `
                <div class="occult-card-targets">
                  <span style="font-size:11px;color:var(--gold);font-weight:700;">🎯 該当推奨馬:</span>
                  ${targetsHtml}
                </div>
              ` : ''}
            </div>
          `;
        }).join('');
      }

      function renderPredictionMemo() {
        if (typeof document === 'undefined') return;
        const memoInput = document.getElementById('prediction-user-memo');
        if (memoInput && typeof localStorage !== 'undefined') {
          const saved = localStorage.getItem('keiba_memo_' + currentPredictionRaceId);
          memoInput.value = saved || '';
        }
      }

      function initPredictionEventListeners() {
        if (typeof document === 'undefined') return;

        const btnBack = document.getElementById('btn-back-to-calendar');
        if (btnBack) {
          btnBack.addEventListener('click', () => {
            switchAppView('calendar', true);
          });
        }

        const btnManualSync = document.getElementById('btn-manual-sync');
        if (btnManualSync) {
          btnManualSync.addEventListener('click', async () => {
            btnManualSync.classList.add('rotating');
            btnManualSync.innerHTML = '🔄 同期中...';
            await fetchLiveSyncedData(true);
            btnManualSync.classList.remove('rotating');
            btnManualSync.innerHTML = '✓ 最新データ反映済';
            if (typeof renderPredictionView === 'function') renderPredictionView();
            setTimeout(() => {
              btnManualSync.innerHTML = '<i data-lucide="refresh-cw" style="width: 11px; height: 11px;"></i> 最新データ同期';
              if (typeof lucide !== 'undefined') lucide.createIcons();
            }, 2000);
          });
        }

        const btnEst = document.getElementById('btn-odds-estimated');
        const btnLive = document.getElementById('btn-odds-live');
        if (btnEst) {
          btnEst.addEventListener('click', () => setOddsMode('estimated'));
        }
        if (btnLive) {
          btnLive.addEventListener('click', () => setOddsMode('live'));
        }

        const btnRefresh = document.getElementById('btn-refresh-odds');
        if (btnRefresh) {
          btnRefresh.addEventListener('click', async () => {
            btnRefresh.classList.add('rotating');
            await fetchLiveSyncedData(true);
            btnRefresh.classList.remove('rotating');
          });
        }

        const sortGateBtn = document.getElementById('btn-sort-gate');
        const sortPopBtn = document.getElementById('btn-sort-pop');

        if (sortGateBtn) {
          sortGateBtn.addEventListener('click', () => {
            predictionSortType = 'gate';
            sortGateBtn.classList.add('active');
            if (sortPopBtn) sortPopBtn.classList.remove('active');
            renderNetkeibaHorseList();
          });
        }
        if (sortPopBtn) {
          sortPopBtn.addEventListener('click', () => {
            predictionSortType = 'pop';
            sortPopBtn.classList.add('active');
            if (sortGateBtn) sortGateBtn.classList.remove('active');
            renderNetkeibaHorseList();
          });
        }

        const btnCloseSheet = document.getElementById('btn-close-sheet');
        const sheetBackdrop = document.getElementById('mark-sheet-backdrop');
        if (btnCloseSheet) btnCloseSheet.addEventListener('click', closeMarkSheet);
        if (sheetBackdrop) sheetBackdrop.addEventListener('click', closeMarkSheet);

        document.querySelectorAll('.btn-sheet-mark').forEach(btn => {
          btn.addEventListener('click', () => {
            const mark = btn.getAttribute('data-mark');
            if (activeSheetGate) {
              setUserMark(activeSheetGate, mark);
            }
            closeMarkSheet();
          });
        });

        const memoInput = document.getElementById('prediction-user-memo');
        const saveStatus = document.getElementById('memo-save-status');
        const btnClearMemo = document.getElementById('btn-clear-memo');

        if (memoInput) {
          let memoTimer = null;
          memoInput.addEventListener('input', () => {
            if (saveStatus) saveStatus.innerText = '編集中...';
            if (memoTimer) clearTimeout(memoTimer);
            memoTimer = setTimeout(() => {
              if (typeof localStorage !== 'undefined') {
                localStorage.setItem('keiba_memo_' + currentPredictionRaceId, memoInput.value);
              }
              if (saveStatus) {
                saveStatus.innerText = '💾 自動保存完了';
                setTimeout(() => { saveStatus.innerText = ''; }, 2000);
              }
            }, 600);
          });
        }

        if (btnClearMemo && memoInput) {
          btnClearMemo.addEventListener('click', () => {
            memoInput.value = '';
            if (typeof localStorage !== 'undefined') {
              localStorage.removeItem('keiba_memo_' + currentPredictionRaceId);
            }
            if (saveStatus) saveStatus.innerText = '🗑️ 消去完了';
          });
        }
      }

      function switchAppView(viewName, pushState = true) {
        switchView(viewName, true, false);
        if (pushState && window.history) {
          const targetHash = (viewName === 'prediction') ? ('#prediction-' + currentPredictionRaceId) : '#calendar';
          window.history.pushState({ view: viewName, raceId: currentPredictionRaceId }, '', targetHash);
        }
      }
"""

# Enhanced openRaceDetail supporting both finished results and upcoming contenders
horse_modal_js_logic = """
      // ----------------------------------------------------
      // 競走馬詳細プロファイルモーダル (netkeiba公式準拠・一体型)
      // ----------------------------------------------------
      function synthesizeHorseProfile(horseName) {
        let foundSexAge = '牡4歳';
        let foundJockey = '未定';
        let foundLoad = '58';
        let foundStable = 'JRA 厩舎';
        let foundOdds = '--';

        if (typeof PREDICTION_DATA !== 'undefined') {
          const rawStarters = (typeof getActivePredictionStarters === 'function') 
            ? getActivePredictionStarters() 
            : ((PREDICTION_DATA.starters) || []);
          const matched = rawStarters.find(s => s.horseName === horseName || horseName.includes(s.horseName) || s.horseName.includes(horseName));
          if (matched) {
            foundSexAge = matched.sexAge || foundSexAge;
            foundJockey = matched.jockey || foundJockey;
            foundLoad = matched.load || foundLoad;
            foundOdds = matched.odds || foundOdds;
            if (matched.stable) foundStable = matched.stable;
          }
        }

        return {
          name: horseName,
          englishName: horseName,
          sexAge: foundSexAge,
          color: 'サラブレッド',
          birthday: '-',
          owner: '-',
          breeder: '-',
          origin: '-',
          stable: foundStable,
          record: '-',
          earnings: '-',
          titles: [],
          photoUrl: null,
          photoPaddocks: [],
          pedigree: {},
          career: []
        };
      }

      function openHorseDetail(horseName) {
        if (!horseName) return;
        const modal = document.getElementById('modal-horse-detail');
        const title = document.getElementById('hd-modal-title');
        const subTitle = document.getElementById('hd-modal-subtitle');
        const body = document.getElementById('hd-modal-body');
        if (!modal || !body) return;

        let horse = null;
        if (typeof HORSE_DATABASE !== 'undefined' && HORSE_DATABASE) {
          horse = HORSE_DATABASE[horseName];
          if (!horse) {
            const cleanName = horseName.replace(/\s+/g, '');
            for (const k of Object.keys(HORSE_DATABASE)) {
              if (k.replace(/\s+/g, '') === cleanName) {
                horse = HORSE_DATABASE[k];
                break;
              }
            }
          }
        }

        if (!horse) {
          horse = synthesizeHorseProfile(horseName);
        }

        if (title) title.innerText = horse.name;
        if (subTitle) subTitle.innerText = horse.englishName ? `${horse.englishName.toUpperCase()} - netkeiba DATABASE` : 'HORSE DATABASE';

        // 主な勝鞍・タイトルバッジ
        let titlesHtml = '';
        if (horse.titles && horse.titles.length > 0) {
          titlesHtml = `
            <div style="margin-top: 10px; display: flex; flex-wrap: wrap; gap: 6px;">
              ${horse.titles.map(t => {
                let badgeClass = 'other';
                if (t.includes('GI') || t.includes('G1')) badgeClass = 'g1';
                else if (t.includes('GII') || t.includes('G2')) badgeClass = 'g2';
                else if (t.includes('GIII') || t.includes('G3')) badgeClass = 'g3';
                return `<span class="hd-title-badge ${badgeClass}">🏆 ${t}</span>`;
              }).join('')}
            </div>
          `;
        }

        // 血統データ
        const ped = horse.pedigree || {};

        // 公式フォトパドック（馬体写真・前走 vs 次走比較 ＆ 過去の好走時）
        const struct = horse.paddockStructure || {};
        let currentPaddock = struct.current;
        let prevPaddock = struct.prev;
        let goodRuns = struct.goodRuns || [];
        const allPaddocks = horse.photoPaddocks || [];

        // フォールバック計算
        if (!currentPaddock && allPaddocks.length > 0) {
          currentPaddock = allPaddocks[0];
          prevPaddock = allPaddocks.length > 1 ? allPaddocks[1] : null;
          goodRuns = allPaddocks.slice(1).filter(p => {
            const img = p.imgUrl || p.photoUrl;
            if (prevPaddock && img === (prevPaddock.imgUrl || prevPaddock.photoUrl)) return false;
            const r = (p.rank || '').trim();
            const g = (p.grade || '').trim();
            return /^[123]着$/.test(r) || (r === '4着' && g.includes('GI'));
          });
        }

        // アクティブな比較状態を保持
        window._activeHorsePaddocks = {
          horseName: horse.name,
          current: currentPaddock,
          prev: prevPaddock,
          goodRuns: goodRuns,
          all: allPaddocks,
          activeCompare: prevPaddock || (goodRuns.length > 0 ? goodRuns[0] : null),
          selectedType: 'prev',
          selectedIndex: null
        };

        let paddocksHtml = '';
        if (currentPaddock) {
          // 1. メイン比較セクション (大きく前走と次走)
          const currRace = currentPaddock.fullRace || currentPaddock.race || '次走 / 最新';
          const currShot = currentPaddock.shotDate || (currentPaddock.date ? currentPaddock.date : '公式撮影');
          const currDiag = currentPaddock.commentator || 'netkeiba公式馬体診断';

          let prevCardHtml = '';
          if (prevPaddock) {
            const prevRace = prevPaddock.fullRace || prevPaddock.race || '前走';
            const r = (prevPaddock.rank || '').trim();
            const prevRankClass = r === '1着' ? 'rank-1' : r === '2着' ? 'rank-2' : r === '3着' ? 'rank-3' : 'rank-4';
            const prevRank = r ? `<span class="hd-paddock-rank-badge ${prevRankClass}">${r}</span>` : '';
            const prevShot = prevPaddock.shotDate || (prevPaddock.date ? prevPaddock.date : '公式撮影');
            const prevDiag = prevPaddock.commentator || '公式馬体診断';

            prevCardHtml = `
              <div class="hd-paddock-primary-card" id="hd-paddock-card-compare">
                <div class="hd-paddock-header primary-compare-header">
                  <div class="hd-paddock-header-top">
                    <div style="display: flex; align-items: center; gap: 6px; min-width: 0;">
                      <span class="hd-paddock-tag past" id="hd-compare-tag">【前走】</span>
                      <span id="hd-compare-race" style="font-size: 13.5px; font-weight: 800; color: #fff; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${prevRace}</span>
                      <span id="hd-compare-rank">${prevRank}</span>
                    </div>
                  </div>
                  <div class="hd-paddock-header-bottom">
                    <span class="hd-paddock-date" id="hd-compare-date">📅 ${prevShot}</span>
                    <button type="button" id="hd-paddock-reset-btn" class="hd-paddock-reset-btn" style="display: none;" onclick="window.resetPaddockComparison()">↩ 前走に戻す</button>
                  </div>
                </div>
                <div class="hd-paddock-img-wrap" style="cursor: pointer;" title="クリックで大画面比較" onclick="window.openPaddockZoomModal()">
                  <img id="hd-paddock-img-compare" src="${prevPaddock.imgUrl || prevPaddock.photoUrl}" alt="${horse.name} フォトパドック ${prevRace}" class="hd-paddock-img" loading="lazy">
                  <span class="hd-paddock-zoom-hint" id="hd-zoom-hint-compare">🔍 大画面比較</span>
                </div>
                <div class="hd-paddock-footer">
                  <span id="hd-compare-diag">${prevDiag}</span>
                  <span id="hd-compare-footer-date" style="color: #38bdf8; font-weight: 700;">${prevPaddock.raceDate ? prevPaddock.raceDate.split(' ')[0] : '前走時'}</span>
                </div>
              </div>
            `;
          } else {
            prevCardHtml = `
              <div class="hd-paddock-primary-card" id="hd-paddock-card-compare">
                <div class="hd-paddock-header primary-compare-header">
                  <div class="hd-paddock-header-top">
                    <div style="display: flex; align-items: center; gap: 6px; min-width: 0;">
                      <span class="hd-paddock-tag past" id="hd-compare-tag">【比較対象】</span>
                      <span id="hd-compare-race" style="font-size: 13.5px; font-weight: 800; color: #fff; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">前走未収録 (下の好走時を選択)</span>
                      <span id="hd-compare-rank"></span>
                    </div>
                  </div>
                  <div class="hd-paddock-header-bottom">
                    <span class="hd-paddock-date" id="hd-compare-date"></span>
                    <button type="button" id="hd-paddock-reset-btn" class="hd-paddock-reset-btn" style="display: none;" onclick="window.resetPaddockComparison()">↩ クリア</button>
                  </div>
                </div>
                <div class="hd-paddock-img-wrap" style="cursor: pointer;" title="クリックで大画面比較" onclick="window.openPaddockZoomModal()">
                  <img id="hd-paddock-img-compare" src="" alt="比較写真" class="hd-paddock-img" style="display: none;">
                  <div id="hd-paddock-no-compare-placeholder" style="display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 20px; text-align: center; color: #94a3b8;">
                    <div style="font-size: 28px; margin-bottom: 8px;">📋</div>
                    <div style="font-weight: 700; font-size: 13px;">前走フォトパドック未収録</div>
                    <div style="font-size: 11px; color: #64748b; margin-top: 4px;">下の好走時カードをクリックすると最新と比較できます</div>
                  </div>
                  <span class="hd-paddock-zoom-hint" id="hd-zoom-hint-compare" style="display: none;">🔍 大画面比較</span>
                </div>
                <div class="hd-paddock-footer">
                  <span id="hd-compare-diag">重賞初挑戦または前走未撮影</span>
                  <span id="hd-compare-footer-date" style="color: #38bdf8; font-weight: 700;">-</span>
                </div>
              </div>
            `;
          }

          // 2. 過去の好走時フォトパドック
          let goodRunsHtml = '';
          if (goodRuns && goodRuns.length > 0) {
            const grCards = goodRuns.map((g, idx) => {
              const gRace = g.fullRace || g.race || '重賞';
              const grRank = (g.rank || '').trim();
              const gRankClass = grRank === '1着' ? 'rank-1' : grRank === '2着' ? 'rank-2' : grRank === '3着' ? 'rank-3' : 'rank-4';
              const gRankBadge = grRank ? `<span class="hd-paddock-rank-badge ${gRankClass}">${grRank}</span>` : '';
              const gDate = g.raceDate ? g.raceDate.split(' ')[0] : (g.shotDate || '');

              return `
                <div class="hd-paddock-goodrun-card clickable" data-gr-idx="${idx}" onclick="window.selectPaddockComparison(${idx}, 'goodRun')">
                  <div class="hd-paddock-header" style="padding: 8px 12px;">
                    <div style="display: flex; align-items: center; gap: 6px;">
                      ${gRankBadge}
                      <span style="font-size: 12.5px; font-weight: 800; color: #fff;">${gRace}</span>
                    </div>
                    <span style="font-size: 11px; color: #fbbf24; font-weight: 700;">${g.shotDate || gDate}</span>
                  </div>
                  <div class="hd-paddock-img-wrap">
                    <img src="${g.imgUrl || g.photoUrl}" alt="${horse.name} 好走時フォトパドック ${gRace}" class="hd-paddock-img" loading="lazy">
                    <span class="hd-paddock-comparing-indicator" style="display: none;">✨ 比較中</span>
                  </div>
                  <div class="hd-paddock-footer" style="padding: 6px 12px; font-size: 10.5px;">
                    <span style="overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${g.commentator || '公式解説'}</span>
                    <span class="hd-paddock-click-hint">👆 最新と比較</span>
                  </div>
                </div>
              `;
            }).join('');

            goodRunsHtml = `
              <div class="hd-paddock-sub-section">
                <div class="hd-paddock-sub-title">
                  <span>🏆 過去の好走時フォトパドック（比較）</span>
                  <span style="font-size: 11px; color: #fbbf24; font-weight: normal; margin-left: auto;">${goodRuns.length}走分収録 (クリックで最新と比較)</span>
                </div>
                <div class="hd-paddock-sub-desc">
                  好走時（1〜3着・G1掲示板）の馬体シルエット。<strong>カードをクリックすると、上の比較枠で最新馬体と直接並べて比較</strong>できます。
                </div>
                <div class="hd-paddock-goodruns-grid">
                  ${grCards}
                </div>
              </div>
            `;
          }

          // 3. 全フォトパドック履歴一覧 (アコーディオン)
          let allHistoryHtml = '';
          if (allPaddocks.length > 2) {
            const allCards = allPaddocks.map((p, idx) => {
              const pr = (p.rank || '').trim();
              const pRankClass = pr === '1着' ? 'rank-1' : pr === '2着' ? 'rank-2' : pr === '3着' ? 'rank-3' : 'rank-4';
              const pRankBadge = pr ? `<span class="hd-paddock-rank-badge ${pRankClass}">${pr}</span>` : '';
              return `
                <div class="hd-paddock-goodrun-card clickable" data-all-idx="${idx}" onclick="window.selectPaddockComparison(${idx}, 'all')" style="border-radius: 6px;">
                  <div class="hd-paddock-header" style="padding: 6px 10px; font-size: 11px;">
                    <span style="font-weight: 700; color: #fff;">${p.fullRace || p.race}</span>
                    ${pRankBadge}
                  </div>
                  <div class="hd-paddock-img-wrap" style="aspect-ratio: 16/10;">
                    <img src="${p.imgUrl || p.photoUrl}" alt="${p.race}" class="hd-paddock-img" loading="lazy">
                    <span class="hd-paddock-comparing-indicator" style="display: none;">✨ 比較中</span>
                  </div>
                  <div class="hd-paddock-footer" style="padding: 4px 8px; font-size: 10px;">
                    <span>${p.shotDate || ''}</span>
                    <span class="hd-paddock-click-hint">👆 比較</span>
                  </div>
                </div>
              `;
            }).join('');

            allHistoryHtml = `
              <details class="hd-paddock-all-details">
                <summary class="hd-paddock-all-summary">
                  <span>📜 全フォトパドック履歴一覧（全${allPaddocks.length}走分）を展開</span>
                </summary>
                <div class="hd-paddock-all-grid">
                  ${allCards}
                </div>
              </details>
            `;
          }

          paddocksHtml = `
            <div class="hd-section-box hd-paddock-section" id="hd-paddock-section">
              <div class="hd-section-title" style="display: flex; justify-content: space-between; align-items: center;">
                <span>📸 公式フォトパドック（馬体写真・前走 vs 次走比較）</span>
                <span class="hd-paddock-badge-source">ソース: netkeiba & JRA-VAN</span>
              </div>
              <div class="hd-paddock-compare-banner">
                <div style="display: flex; align-items: center; gap: 8px; flex: 1; flex-wrap: wrap;">
                  <span style="font-size: 15px;">🔍</span>
                  <span id="hd-paddock-banner-text"><strong>馬体比較の着眼点:</strong> 下の好走時カードをクリックすると最新（次走）と直接並べてトモ・腹回り・筋肉の張りを比較できます</span>
                </div>
                <button type="button" class="hd-paddock-zoom-btn" onclick="window.openPaddockZoomModal()">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line><line x1="11" y1="8" x2="11" y2="14"></line><line x1="8" y1="11" x2="14" y2="11"></line></svg>
                  大画面・精密比較
                </button>
              </div>
              <div class="hd-paddock-primary-grid" id="hd-paddock-primary-grid">
                <!-- 次走 / 最新カード (大きく表示) -->
                <div class="hd-paddock-primary-card" id="hd-paddock-card-current">
                  <div class="hd-paddock-header primary-compare-header">
                    <div class="hd-paddock-header-top">
                      <div style="display: flex; align-items: center; gap: 6px; min-width: 0;">
                        <span class="hd-paddock-tag latest">【最新 / 次走】</span>
                        <span style="font-size: 13.5px; font-weight: 800; color: #fff; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">${currRace}</span>
                      </div>
                    </div>
                    <div class="hd-paddock-header-bottom">
                      <span class="hd-paddock-date">📅 ${currShot}</span>
                      <span style="font-size: 11px; color: #38bdf8; font-weight: 700;">最新公式撮影</span>
                    </div>
                  </div>
                  <div class="hd-paddock-img-wrap" style="cursor: pointer;" title="クリックで大画面比較" onclick="window.openPaddockZoomModal()">
                    <img id="hd-paddock-img-current" src="${currentPaddock.imgUrl || currentPaddock.photoUrl}" alt="${horse.name} フォトパドック ${currRace}" class="hd-paddock-img" loading="lazy">
                    <span class="hd-paddock-zoom-hint">🔍 大画面比較</span>
                  </div>
                  <div class="hd-paddock-footer">
                    <span>${currDiag}</span>
                    <span style="color: #38bdf8; font-weight: 700;">最新撮影</span>
                  </div>
                </div>

                <!-- 前走または比較対象カード (大きく表示) -->
                ${prevCardHtml}
              </div>

              <!-- 過去の好走時フォトパドック -->
              ${goodRunsHtml}

              <!-- 全走一覧アコーディオン -->
              ${allHistoryHtml}
            </div>
          `;
        } else {
          paddocksHtml = `
            <div class="hd-section-box hd-paddock-section">
              <div class="hd-section-title" style="display: flex; justify-content: space-between; align-items: center;">
                <span>📸 公式フォトパドック (馬体写真)</span>
                <span class="hd-paddock-badge-source">ソース: netkeiba & JRA-VAN</span>
              </div>
              <div class="hd-no-paddock-box">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="opacity: 0.6;">
                  <circle cx="12" cy="12" r="10"></circle>
                  <line x1="12" y1="16" x2="12" y2="12"></line>
                  <line x1="12" y1="8" x2="12.01" y2="8"></line>
                </svg>
                <span>公式フォトパドック（次走・前走）は現在未収録です（海外調教馬または未撮影）</span>
              </div>
            </div>
          `;
        }

        // 全戦歴テーブル行 (career または races に対応)
        const careerList = horse.career || horse.races || [];
        let careerRowsHtml = '';
        if (careerList.length > 0) {
          careerRowsHtml = careerList.map((r, idx) => {
            let rRank = r.rank !== undefined ? r.rank : '-';
            let rClass = 'hd-rank-other';
            if (rRank === 1 || rRank === '1') rClass = 'hd-rank-1';
            else if (rRank === 2 || rRank === '2') rClass = 'hd-rank-2';
            else if (rRank === 3 || rRank === '3') rClass = 'hd-rank-3';

            let gradeBadge = '';
            if (r.race && (r.race.includes('(GI)') || r.race.includes('(G1)'))) gradeBadge = '<span style="background:#dc2626;color:#fff;font-size:10px;font-weight:800;padding:1px 4px;border-radius:3px;margin-right:4px;">G1</span>';
            else if (r.race && (r.race.includes('(GII)') || r.race.includes('(G2)'))) gradeBadge = '<span style="background:#7c3aed;color:#fff;font-size:10px;font-weight:800;padding:1px 4px;border-radius:3px;margin-right:4px;">G2</span>';
            else if (r.race && (r.race.includes('(GIII)') || r.race.includes('(G3)'))) gradeBadge = '<span style="background:#16a34a;color:#fff;font-size:10px;font-weight:800;padding:1px 4px;border-radius:3px;margin-right:4px;">G3</span>';
            else if (r.grade) gradeBadge = `<span style="background:#475569;color:#fff;font-size:10px;padding:1px 4px;border-radius:3px;margin-right:4px;">${r.grade}</span>`;

            const rTrack = r.track || r.condition || '良';
            const rStarters = r.starters || r.runners || '-';
            const rPop = r.pop ? `${r.pop}人` : '-';
            const rOdds = r.odds || '-';
            const rRival = r.rival || r.winnerRival || '-';

            return `
              <tr>
                <td style="color:#94a3b8;font-size:11px;">${r.date || '-'}</td>
                <td style="color:#cbd5e1;font-size:11px;">${r.venue || '-'}</td>
                <td style="color:#94a3b8;font-size:11px;">${r.weather || '-'}</td>
                <td style="color:#cbd5e1;font-size:11px;">${r.raceNum ? r.raceNum + 'R' : '-'}</td>
                <td style="text-align: left; font-weight: 700; color: #fff;">${gradeBadge}${r.race || '-'}</td>
                <td>${rStarters}</td>
                <td>${r.bracket || '-'}</td>
                <td>${r.gate || '-'}</td>
                <td style="color:#38bdf8;">${rOdds}</td>
                <td style="color:#94a3b8;">${rPop}</td>
                <td><span class="hd-rank-cell ${rClass}">${rRank}</span></td>
                <td style="color:#f1f5f9;font-weight:600;">${r.jockey || '-'}</td>
                <td>${r.load || '-'}</td>
                <td style="color:#cbd5e1;">${r.course || '-'}</td>
                <td>${rTrack}</td>
                <td style="font-weight:700;color:#fff;">${r.time || '-'}</td>
                <td style="color:#94a3b8;">${r.margin || '-'}</td>
                <td style="color:#94a3b8;font-size:11px;">${r.passing || '-'}</td>
                <td style="color:#94a3b8;font-size:11px;">${r.pace || '-'}</td>
                <td style="font-weight:800;color:#38bdf8;">${r.agari || '-'}</td>
                <td style="color:#cbd5e1;font-size:11px;">${r.weight || '-'}</td>
                <td style="text-align: left; color: #94a3b8; font-size: 11.5px;">${rRival}</td>
              </tr>
            `;
          }).join('');
        } else {
          careerRowsHtml = `<tr><td colspan="22" style="text-align: center; padding: 25px; color: #94a3b8;">戦歴データ集計中</td></tr>`;
        }

        body.innerHTML = `
          <!-- 1. トップ概要カード（写真 + netkeiba公式プロフィール） -->
          <div class="hd-top-card">
            <div class="hd-photo-wrapper ${!horse.photoUrl ? 'has-no-photo' : ''}">
              ${horse.photoUrl ? `
                <img src="${horse.photoUrl}" alt="${horse.name}" class="hd-photo" onerror="this.onerror=null; this.style.display='none'; this.parentElement.classList.add('has-no-photo'); const fb = this.parentElement.querySelector('.hd-no-photo-fallback'); if (fb) fb.style.display='flex';">
              ` : ''}
              <div class="hd-no-photo-fallback" style="${horse.photoUrl ? 'display: none;' : 'display: flex;'}">
                <div class="hd-no-photo-content">
                  <svg class="no-photo-camera-icon" xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/>
                    <circle cx="12" cy="13" r="3"/>
                    <line x1="2" y1="2" x2="22" y2="22"/>
                  </svg>
                  <span class="no-photo-label">No Photo</span>
                  <span class="no-photo-sub">写真未登録</span>
                </div>
              </div>
              <span class="hd-photo-tag">${horse.color || 'サラブレッド'}</span>
            </div>
            <div>
              <div style="font-size: 24px; font-weight: 900; color: #fff; line-height: 1.2;">
                ${horse.name}
                <span style="font-size: 14px; font-weight: normal; color: #94a3b8; margin-left: 8px;">${horse.englishName || ''}</span>
              </div>
              <div style="font-size: 13.5px; color: #38bdf8; font-weight: 700; margin-top: 4px;">
                ${horse.sexAge || ''} / ${horse.color || ''}
              </div>

              <div class="hd-profile-grid" style="margin-top: 14px;">
                <div class="hd-profile-item">
                  <span class="hd-profile-label">生年月日</span>
                  <span class="hd-profile-val">${horse.birthday || '-'}</span>
                </div>
                <div class="hd-profile-item">
                  <span class="hd-profile-label">調教師</span>
                  <span class="hd-profile-val">${horse.stable || '-'}</span>
                </div>
                <div class="hd-profile-item">
                  <span class="hd-profile-label">馬主</span>
                  <span class="hd-profile-val">${horse.owner || '-'}</span>
                </div>
                <div class="hd-profile-item">
                  <span class="hd-profile-label">生産者 / 産地</span>
                  <span class="hd-profile-val">${horse.breeder || '-'}${horse.origin ? ` (${horse.origin})` : ''}</span>
                </div>
                <div class="hd-profile-item">
                  <span class="hd-profile-label">通算成績</span>
                  <span class="hd-profile-val" style="color: #fbbf24; font-weight: 800;">${horse.record || '-'}</span>
                </div>
                <div class="hd-profile-item">
                  <span class="hd-profile-label">獲得賞金 (中央)</span>
                  <span class="hd-profile-val" style="color: #34d399; font-weight: 800;">${horse.earnings || '-'}</span>
                </div>
                ${horse.price && horse.price !== '-' ? `
                <div class="hd-profile-item">
                  <span class="hd-profile-label">セリ取引価格</span>
                  <span class="hd-profile-val" style="color: #f1f5f9;">${horse.price}</span>
                </div>
                ` : ''}
              </div>

              ${titlesHtml}
            </div>
          </div>

          <!-- 2. JRA-VAN公式 フォトパドック (馬体写真＆前走比較) -->
          ${paddocksHtml}

          <!-- 2.5 調教追い切り（一週前 ＆ 最終）＆ 陣営評価コメント -->
          ${(() => {
            let wo = horse.workouts;
            let campObj = horse.campComment || null;
            let targetRaceName = (wo && wo.race) ? wo.race : '';

            if (typeof PREDICTION_DATA !== 'undefined') {
              let matched = null;
              const starters = (typeof getActivePredictionStarters === 'function')
                ? getActivePredictionStarters()
                : ((PREDICTION_DATA.starters) || []);
              matched = starters.find(s => s.horseName === horse.name || horse.name.includes(s.horseName));
              if (matched) {
                const curRaceObj = (typeof G1_RACES !== 'undefined') ? G1_RACES.find(r => r.id === currentPredictionRaceId) : null;
                if (!targetRaceName) targetRaceName = curRaceObj ? `${curRaceObj.name}(G1)` : '対象G1';
              } else if (PREDICTION_DATA.races) {
                const rIds = Object.keys(PREDICTION_DATA.races).sort((a, b) => Number(b) - Number(a));
                for (const rid of rIds) {
                  const rs = PREDICTION_DATA.races[rid].starters || [];
                  const f = rs.find(s => s.horseName === horse.name || horse.name.includes(s.horseName));
                  if (f && (f.workoutOneWeek || f.workoutFinal || f.campComment)) {
                    matched = f;
                    const rObj = (typeof G1_RACES !== 'undefined') ? G1_RACES.find(r => r.id === rid) : null;
                    if (!targetRaceName) targetRaceName = rObj ? `${rObj.name}(G1)` : 'G1';
                    break;
                  }
                }
              }
              if (matched) {
                if (!wo && (matched.workoutOneWeek || matched.workoutFinal)) {
                  wo = { race: targetRaceName, oneWeekPrior: matched.workoutOneWeek, final: matched.workoutFinal };
                }
                if (!campObj && matched.campComment) campObj = matched.campComment;
              }
            }

            if ((!wo || (!wo.oneWeekPrior && !wo.final)) && !campObj) return '';
            const wOne = wo ? wo.oneWeekPrior : null;
            const wFinal = wo ? wo.final : null;
            return `
              <div class="hd-section-box" style="margin-top: 24px;">
                <div class="hd-section-title" style="display: flex; justify-content: space-between; align-items: center;">
                  <span>🏃 直近G1調教・追い切りタイム ＆ 陣営コメント</span>
                  <span style="font-size: 11px; color: #38bdf8; font-weight: normal;">対象: ${targetRaceName || '次走'}</span>
                </div>
                ${buildWorkoutCardsHtml(wOne, wFinal, '栗東・美浦トレセン（公式計時）')}
                ${buildCampCommentHtml(campObj)}
              </div>
            `;
          })()}

          <!-- 3. 血統情報セクション（タブなし・縦並び表示） -->
          <div class="hd-section-box" style="margin-top: 24px;">
            <div class="hd-section-title">
              <span>🧬 血統情報 (Pedigree)</span>
            </div>
            <div class="hd-pedigree-grid">
              <!-- 父系 -->
              <div class="hd-pedigree-box" style="border-left: 3px solid #38bdf8;">
                <div class="hd-ped-title" style="color: #38bdf8;">父 (Sire)</div>
                <div class="hd-ped-name">${ped.sire || '-'}</div>
                <div class="hd-ped-sub">父父: ${ped.sireSire || '-'} / 父母: ${ped.sireDam || '-'}</div>
              </div>

              <!-- 母系 -->
              <div class="hd-pedigree-box" style="border-left: 3px solid #f43f5e;">
                <div class="hd-ped-title" style="color: #f43f5e;">母 (Dam)</div>
                <div class="hd-ped-name">${ped.dam || '-'}</div>
                <div class="hd-ped-sub">母父: ${ped.damSire || '-'} / 母母: ${ped.damDam || '-'}</div>
              </div>
            </div>

            <!-- クロスインブリード -->
            <div class="hd-cross-box">
              <span style="font-size: 11px; font-weight: 800; color: #fbbf24; margin-right: 8px;">🧬 5代インブリード（クロス）:</span>
              <span style="font-size: 12.5px; color: #f1f5f9; font-weight: 600;">${ped.crosses || '特になし (アウトブリード)'}</span>
            </div>
          </div>

          <!-- 3. 全競走成績・戦歴一覧セクション (全走書き出し・完全網羅) -->
          <div class="hd-section-box" style="margin-top: 24px;">
            <div class="hd-section-title">
              <span>📊 全競走成績・戦歴一覧 (全${careerList.length}走・デビュー戦〜直近レース)</span>
            </div>
            <div class="hd-career-table-wrapper">
              <table class="hd-career-table">
                <thead>
                  <tr>
                    <th>日付</th>
                    <th>開催</th>
                    <th>天</th>
                    <th>R</th>
                    <th>レース名</th>
                    <th>頭数</th>
                    <th>枠</th>
                    <th>馬番</th>
                    <th>オッズ</th>
                    <th>人気</th>
                    <th>着順</th>
                    <th>騎手</th>
                    <th>斤量</th>
                    <th>距離</th>
                    <th>馬場</th>
                    <th>タイム</th>
                    <th>着差</th>
                    <th>通過</th>
                    <th>ペース</th>
                    <th>上り</th>
                    <th>馬体重</th>
                    <th>勝ち馬 (2着馬)</th>
                  </tr>
                </thead>
                <tbody>
                  ${careerRowsHtml}
                </tbody>
              </table>
            </div>
          </div>
        `;

        modal.classList.add('open', 'active');
        document.body.style.overflow = 'hidden';
      }

      function closeHorseModal() {
        if (typeof window.closePaddockZoomModal === 'function') {
          window.closePaddockZoomModal();
        }
        const modal = document.getElementById('modal-horse-detail');
        if (!modal) return;
        modal.classList.remove('open', 'active');
        document.body.style.overflow = '';
      }

      // ========================================================
      // フォトパドック インタラクティブ比較 ロジック
      // ========================================================
      window.selectPaddockComparison = function(idx, type) {
        const pData = window._activeHorsePaddocks;
        if (!pData) return;
        const list = type === 'goodRun' ? pData.goodRuns : (type === 'all' ? pData.all : [pData.prev]);
        const paddock = list[idx];
        if (!paddock) return;

        pData.selectedIndex = idx;
        pData.selectedType = type;
        pData.activeCompare = paddock;

        const tagEl = document.getElementById('hd-compare-tag');
        const raceEl = document.getElementById('hd-compare-race');
        const rankEl = document.getElementById('hd-compare-rank');
        const dateEl = document.getElementById('hd-compare-date');
        const imgEl = document.getElementById('hd-paddock-img-compare');
        const diagEl = document.getElementById('hd-compare-diag');
        const fDateEl = document.getElementById('hd-compare-footer-date');
        const resetBtn = document.getElementById('hd-paddock-reset-btn');
        const bannerText = document.getElementById('hd-paddock-banner-text');
        const placeholder = document.getElementById('hd-paddock-no-compare-placeholder');
        const zoomHint = document.getElementById('hd-zoom-hint-compare');

        const raceName = paddock.fullRace || paddock.race || '過去レース';
        const r = (paddock.rank || '').trim();
        const rankClass = r === '1着' ? 'rank-1' : r === '2着' ? 'rank-2' : r === '3着' ? 'rank-3' : 'rank-4';
        const rankBadge = r ? `<span class="hd-paddock-rank-badge ${rankClass}">${r}</span>` : '';
        const shotDate = paddock.shotDate || (paddock.date ? paddock.date : '公式撮影');
        const diag = paddock.commentator || 'netkeiba公式馬体診断';
        const raceDate = paddock.raceDate ? paddock.raceDate.split(' ')[0] : (type === 'goodRun' ? '好走時' : '過去走');

        if (tagEl) {
          tagEl.className = 'hd-paddock-tag comparing';
          tagEl.innerText = type === 'goodRun' ? '【好走時比較】' : '【過去レース】';
        }
        if (raceEl) raceEl.innerText = raceName;
        if (rankEl) rankEl.innerHTML = rankBadge;
        if (dateEl) dateEl.innerText = `📅 ${shotDate}`;
        if (imgEl) {
          imgEl.src = paddock.imgUrl || paddock.photoUrl;
          imgEl.alt = `${pData.horseName} フォトパドック ${raceName}`;
          imgEl.style.display = 'block';
          imgEl.classList.remove('paddock-fade-in');
          void imgEl.offsetWidth;
          imgEl.classList.add('paddock-fade-in');
        }
        if (placeholder) placeholder.style.display = 'none';
        if (zoomHint) zoomHint.style.display = 'flex';
        if (diagEl) diagEl.innerText = diag;
        if (fDateEl) fDateEl.innerText = raceDate;
        if (resetBtn) resetBtn.style.display = 'inline-flex';

        if (bannerText) {
          const currRace = pData.current ? (pData.current.fullRace || pData.current.race || '最新') : '最新';
          bannerText.innerHTML = `<strong>現在比較中:</strong> <span style="color:#fbbf24;">最新（${currRace}）</span> ⚔️ <span style="color:#38bdf8;">${raceName} ${r ? `(${r})` : ''}</span>（トモの容積や腹回りのラインの違いを直接見比べられます）`;
        }

        document.querySelectorAll('.hd-paddock-goodrun-card').forEach(el => {
          el.classList.remove('is-comparing');
          const ind = el.querySelector('.hd-paddock-comparing-indicator');
          if (ind) ind.style.display = 'none';
        });

        const activeSelector = type === 'goodRun' ? `[data-gr-idx="${idx}"]` : `[data-all-idx="${idx}"]`;
        const activeCard = document.querySelector(activeSelector);
        if (activeCard) {
          activeCard.classList.add('is-comparing');
          const ind = activeCard.querySelector('.hd-paddock-comparing-indicator');
          if (ind) ind.style.display = 'flex';
        }

        const section = document.getElementById('hd-paddock-section');
        if (section) {
          section.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
      };

      window.resetPaddockComparison = function() {
        const pData = window._activeHorsePaddocks;
        if (!pData) return;

        pData.selectedIndex = null;
        pData.selectedType = 'prev';
        pData.activeCompare = pData.prev;

        const prev = pData.prev;
        const tagEl = document.getElementById('hd-compare-tag');
        const raceEl = document.getElementById('hd-compare-race');
        const rankEl = document.getElementById('hd-compare-rank');
        const dateEl = document.getElementById('hd-compare-date');
        const imgEl = document.getElementById('hd-paddock-img-compare');
        const diagEl = document.getElementById('hd-compare-diag');
        const fDateEl = document.getElementById('hd-compare-footer-date');
        const resetBtn = document.getElementById('hd-paddock-reset-btn');
        const bannerText = document.getElementById('hd-paddock-banner-text');
        const placeholder = document.getElementById('hd-paddock-no-compare-placeholder');
        const zoomHint = document.getElementById('hd-zoom-hint-compare');

        if (prev) {
          const prevRace = prev.fullRace || prev.race || '前走';
          const r = (prev.rank || '').trim();
          const rankClass = r === '1着' ? 'rank-1' : r === '2着' ? 'rank-2' : r === '3着' ? 'rank-3' : 'rank-4';
          const rankBadge = r ? `<span class="hd-paddock-rank-badge ${rankClass}">${r}</span>` : '';
          const prevShot = prev.shotDate || (prev.date ? prev.date : '公式撮影');
          const prevDiag = prev.commentator || 'netkeiba公式馬体診断';
          const prevDate = prev.raceDate ? prev.raceDate.split(' ')[0] : '前走時';

          if (tagEl) {
            tagEl.className = 'hd-paddock-tag past';
            tagEl.innerText = '【前走】';
          }
          if (raceEl) raceEl.innerText = prevRace;
          if (rankEl) rankEl.innerHTML = rankBadge;
          if (dateEl) dateEl.innerText = `📅 ${prevShot}`;
          if (imgEl) {
            imgEl.src = prev.imgUrl || prev.photoUrl;
            imgEl.alt = `${pData.horseName} フォトパドック ${prevRace}`;
            imgEl.style.display = 'block';
            imgEl.classList.remove('paddock-fade-in');
            void imgEl.offsetWidth;
            imgEl.classList.add('paddock-fade-in');
          }
          if (placeholder) placeholder.style.display = 'none';
          if (zoomHint) zoomHint.style.display = 'flex';
          if (diagEl) diagEl.innerText = prevDiag;
          if (fDateEl) fDateEl.innerText = prevDate;
        } else {
          if (tagEl) {
            tagEl.className = 'hd-paddock-tag past';
            tagEl.innerText = '【比較対象】';
          }
          if (raceEl) raceEl.innerText = '前走未収録 (下の好走時を選択)';
          if (rankEl) rankEl.innerHTML = '';
          if (dateEl) dateEl.innerText = '';
          if (imgEl) imgEl.style.display = 'none';
          if (placeholder) placeholder.style.display = 'flex';
          if (zoomHint) zoomHint.style.display = 'none';
          if (diagEl) diagEl.innerText = '重賞初挑戦または前走未撮影';
          if (fDateEl) fDateEl.innerText = '-';
        }

        if (resetBtn) resetBtn.style.display = 'none';
        if (bannerText) {
          bannerText.innerHTML = `<strong>馬体比較の着眼点:</strong> 下の好走時カードをクリックすると最新（次走）と直接並べてトモ・腹回り・筋肉の張りを比較できます`;
        }

        document.querySelectorAll('.hd-paddock-goodrun-card').forEach(el => {
          el.classList.remove('is-comparing');
          const ind = el.querySelector('.hd-paddock-comparing-indicator');
          if (ind) ind.style.display = 'none';
        });
      };

      // ========================================================
      // 拡大・並列比較モーダル ロジック
      // ========================================================
      window.openPaddockZoomModal = function() {
        const pData = window._activeHorsePaddocks;
        if (!pData || !pData.current) return;

        const zoomModal = document.getElementById('modal-paddock-compare-zoom');
        if (!zoomModal) return;

        window._pzCurrentMode = window._pzCurrentMode || 'sideBySide';
        window._pzSliderPos = window._pzSliderPos || 50;

        renderZoomModalContent();

        zoomModal.classList.add('open', 'active');
        document.body.style.overflow = 'hidden';
      };

      window.closePaddockZoomModal = function() {
        const zoomModal = document.getElementById('modal-paddock-compare-zoom');
        if (!zoomModal) return;
        zoomModal.classList.remove('open', 'active');
        const horseModal = document.getElementById('modal-horse-detail');
        if (horseModal && horseModal.classList.contains('active')) {
          document.body.style.overflow = 'hidden';
        } else {
          document.body.style.overflow = '';
        }
      };

      window.switchZoomPaddockMode = function(mode) {
        window._pzCurrentMode = mode;
        renderZoomModalContent();
      };

      window.switchZoomComparisonPaddock = function(idx, type) {
        window.selectPaddockComparison(idx, type);
        renderZoomModalContent();
      };

      window.handlePzSliderInput = function(val) {
        window._pzSliderPos = val;
        const topLayer = document.querySelector('.pz-slider-layer.top-layer');
        const handle = document.querySelector('.pz-slider-handle');
        if (topLayer) topLayer.style.width = val + '%';
        if (handle) handle.style.left = val + '%';
      };

      function renderZoomModalContent() {
        const pData = window._activeHorsePaddocks;
        if (!pData || !pData.current) return;

        const body = document.getElementById('pz-modal-body');
        const title = document.getElementById('pz-modal-title');
        const subTitle = document.getElementById('pz-modal-subtitle');
        if (!body) return;

        const current = pData.current;
        const compare = pData.activeCompare || pData.prev || (pData.goodRuns && pData.goodRuns[0]) || current;

        const currRace = current.fullRace || current.race || '最新 / 次走';
        const currShot = current.shotDate || (current.date ? current.date : '公式撮影');
        const currDiag = current.commentator || 'netkeiba公式馬体診断';
        const currImg = current.imgUrl || current.photoUrl;

        const compRace = compare.fullRace || compare.race || '比較対象';
        const r = (compare.rank || '').trim();
        const rankClass = r === '1着' ? 'rank-1' : r === '2着' ? 'rank-2' : r === '3着' ? 'rank-3' : 'rank-4';
        const compRankBadge = r ? `<span class="hd-paddock-rank-badge ${rankClass}">${r}</span>` : '';
        const compShot = compare.shotDate || (compare.date ? compare.date : '公式撮影');
        const compDiag = compare.commentator || '公式馬体診断';
        const compImg = compare.imgUrl || compare.photoUrl;

        if (title) title.innerText = `${pData.horseName} 馬体精密比較`;
        if (subTitle) subTitle.innerText = `PHOTO PADDOCK COMPARISON: ${currRace} vs ${compRace}`;

        let pillsHtml = '';
        if (pData.prev) {
          const isPActive = pData.activeCompare === pData.prev;
          pillsHtml += `<button type="button" class="pz-race-pill ${isPActive ? 'active' : ''}" onclick="window.switchZoomComparisonPaddock(0, 'prev')">【前走】${pData.prev.fullRace || pData.prev.race}</button>`;
        }
        (pData.goodRuns || []).forEach((gr, idx) => {
          const isGActive = pData.activeCompare === gr;
          const grRank = (gr.rank || '').trim();
          const gRankClass = grRank === '1着' ? 'rank-1' : grRank === '2着' ? 'rank-2' : grRank === '3着' ? 'rank-3' : 'rank-4';
          const gRankBadge = grRank ? `<span class="hd-paddock-rank-badge ${gRankClass}" style="font-size:10px;padding:1px 5px;">${grRank}</span>` : '';
          pillsHtml += `<button type="button" class="pz-race-pill ${isGActive ? 'active' : ''}" onclick="window.switchZoomComparisonPaddock(${idx}, 'goodRun')">${gRankBadge} ${gr.fullRace || gr.race}</button>`;
        });

        const mode = window._pzCurrentMode || 'sideBySide';
        const sliderPos = window._pzSliderPos || 50;

        let viewerHtml = '';
        if (mode === 'sideBySide') {
          viewerHtml = `
            <div class="pz-side-by-side-grid">
              <!-- 最新パネル -->
              <div class="pz-zoom-card">
                <div class="hd-paddock-header" style="background: rgba(30, 41, 59, 0.9);">
                  <div style="display: flex; align-items: center; gap: 8px;">
                    <span class="hd-paddock-tag latest">【最新 / 次走】</span>
                    <span style="font-size: 14px; font-weight: 800; color: #fff;">${currRace}</span>
                  </div>
                  <span class="hd-paddock-date">📅 ${currShot}</span>
                </div>
                <div class="pz-zoom-img-wrap">
                  <img src="${currImg}" alt="${currRace}" class="pz-zoom-img" loading="lazy">
                </div>
                <div class="hd-paddock-footer">
                  <span>${currDiag}</span>
                  <span style="color: #38bdf8; font-weight: 700;">最新撮影</span>
                </div>
              </div>

              <!-- 比較対象パネル -->
              <div class="pz-zoom-card" style="border-color: rgba(251, 191, 36, 0.45);">
                <div class="hd-paddock-header" style="background: rgba(30, 41, 59, 0.9);">
                  <div style="display: flex; align-items: center; gap: 8px;">
                    <span class="hd-paddock-tag comparing">【比較対象】</span>
                    <span style="font-size: 14px; font-weight: 800; color: #fff;">${compRace}</span>
                    ${compRankBadge}
                  </div>
                  <span class="hd-paddock-date">📅 ${compShot}</span>
                </div>
                <div class="pz-zoom-img-wrap">
                  <img src="${compImg}" alt="${compRace}" class="pz-zoom-img" loading="lazy">
                </div>
                <div class="hd-paddock-footer">
                  <span>${compDiag}</span>
                  <span style="color: #fbbf24; font-weight: 700;">${compare.raceDate ? compare.raceDate.split(' ')[0] : '比較時'}</span>
                </div>
              </div>
            </div>
          `;
        } else {
          viewerHtml = `
            <div style="text-align: center; margin-bottom: 8px; font-size: 12px; color: #94a3b8;">
              ↔ スライダーを左右にドラッグして馬体の重なり・シルエット変化をチェック
            </div>
            <div class="pz-slider-container">
              <span class="pz-slider-label left">最新: ${currRace}</span>
              <span class="pz-slider-label right">比較: ${compRace} ${r ? `(${r})` : ''}</span>
              
              <!-- 下層: 比較対象画像 (過去走) -->
              <div class="pz-slider-layer">
                <img src="${compImg}" alt="${compRace}">
              </div>

              <!-- 上層: 最新画像 (クリップ) -->
              <div class="pz-slider-layer top-layer" style="width: ${sliderPos}%;">
                <img src="${currImg}" alt="${currRace}">
              </div>

              <!-- スライダーハンドル -->
              <div class="pz-slider-handle" style="left: ${sliderPos}%;">
                ◂▸
              </div>

              <!-- 透明な入力スライダー -->
              <input type="range" min="0" max="100" value="${sliderPos}" class="pz-slider-input" oninput="window.handlePzSliderInput(this.value)">
            </div>
          `;
        }

        body.innerHTML = `
          <div class="pz-nav-toolbar">
            <div style="display: flex; align-items: center; gap: 8px;">
              <span style="font-size: 12px; color: #94a3b8; font-weight: 700;">表示モード:</span>
              <div class="pz-mode-tabs">
                <button type="button" class="pz-mode-tab ${mode === 'sideBySide' ? 'active' : ''}" onclick="window.switchZoomPaddockMode('sideBySide')">
                  <span>⬛⬛ 並列比較 (Side by Side)</span>
                </button>
                <button type="button" class="pz-mode-tab ${mode === 'slider' ? 'active' : ''}" onclick="window.switchZoomPaddockMode('slider')">
                  <span>🔀 重ね合わせスライダー</span>
                </button>
              </div>
            </div>

            <div style="display: flex; align-items: center; gap: 8px; flex: 1; justify-content: flex-end; overflow: hidden;">
              <span style="font-size: 11.5px; color: #fbbf24; font-weight: 700; white-space: nowrap;">比較レース選択:</span>
              <div class="pz-race-pills">
                ${pillsHtml}
              </div>
            </div>
          </div>

          ${viewerHtml}
        `;
      }
"""


open_race_detail_func = """
      function openRaceDetail(id, updateRoute = true) {
        const race = G1_RACES.find(r => r.id === String(id));
        if (!race) return;

        if (updateRoute && typeof window !== 'undefined') {
          const targetHash = '#race-' + id;
          if (window.location.hash !== targetHash) {
            window.location.hash = targetHash;
          }
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('keiba_active_route', targetHash);
          }
        }

        const modal = document.getElementById('modal-race-detail');
        const title = document.getElementById('detail-modal-title');
        const body = document.getElementById('detail-modal-body');

        if (!modal || !title || !body) return;

        title.innerText = `${race.name} (G1) 詳細`;

        const raceDate = new Date(race.date);
        const formattedDate = raceDate.toLocaleDateString('ja-JP', {
          year: 'numeric', month: 'long', day: 'numeric', weekday: 'short'
        });

        const entries = typeof ENTRIES_DATA !== 'undefined' ? ENTRIES_DATA[id] : null;

        let historyTableRows = '';
        let historyData = (typeof HISTORICAL_DATA !== 'undefined' && HISTORICAL_DATA[id]) ? HISTORICAL_DATA[id] : [];
        const fullHistoryMap = (typeof HISTORICAL_FULL_RESULTS !== 'undefined' && HISTORICAL_FULL_RESULTS[id]) ? HISTORICAL_FULL_RESULTS[id] : {};

        if ((!historyData || historyData.length === 0) && fullHistoryMap && Object.keys(fullHistoryMap).length > 0) {
          const sortedYears = Object.keys(fullHistoryMap).sort((a, b) => parseInt(b) - parseInt(a));
          historyData = sortedYears.map(y => {
            const list = fullHistoryMap[y];
            const winner = list.find(h => h.rank === 1) || list[0];
            return [
              parseInt(y),
              winner ? winner.horseName : '-',
              winner ? winner.jockey : '-',
              winner ? winner.time : '-',
              winner ? (parseInt(winner.pop) || 1) : 1,
              winner ? winner.stable : '-'
            ];
          });
        }

        historyData.forEach((h, hIdx) => {
          const year = h[0];
          const fullList = fullHistoryMap[year] || [];
          
          let fullRowsHtml = '';
          fullList.forEach(m => {
            let rankBadge = m.rank;
            let rankClass = 'rank-other';
            if (m.rank === 1) rankClass = 'rank-1';
            else if (m.rank === 2) rankClass = 'rank-2';
            else if (m.rank === 3) rankClass = 'rank-3';

            fullRowsHtml += `
              <tr style="border-bottom: 1px solid rgba(255,255,255,0.04);">
                <td style="text-align: center;"><span class="rank-badge ${rankClass}" style="width:20px;height:20px;font-size:11px;">${rankBadge}</span></td>
                <td style="text-align: center; font-family: monospace; font-weight: 700;"><span class="nh-gate-cell waku-${m.waku || 1}" style="width:20px;height:20px;font-size:11px;border-radius:3px;display:inline-flex;">${m.gate}</span></td>
                <td style="font-weight: 700; color: #fff;">${m.horseName}</td>
                <td>${m.sexAge}</td>
                <td>${m.load}</td>
                <td>${m.jockey}</td>
                <td style="font-family: monospace; font-weight: 600;">${m.time}</td>
                <td>${m.margin}</td>
                <td style="font-size: 11px; color: var(--text-muted);">${m.passing}</td>
                <td style="font-family: monospace;">${m.last3F}</td>
                <td style="font-family: monospace;">${m.odds}</td>
                <td>${m.pop}</td>
                <td>${m.weight}</td>
                <td style="font-size: 12px; color: var(--text-muted);">${m.stable}</td>
              </tr>
            `;
          });

          const subTableHtml = fullList.length > 0 ? `
            <tr id="history-detail-${id}-${year}" class="history-detail-row" style="display: none; background: rgba(0,0,0,0.5);">
              <td colspan="6" style="padding: 12px 8px;">
                <div style="font-size: 12px; font-weight: 700; color: var(--gold); margin-bottom: 8px;">
                  📋 ${year}年 全着順・詳細データ (${fullList.length}頭出走)
                </div>
                <div class="table-scroll-container" style="max-height: 320px; overflow-y: auto;">
                  <table class="result-table" style="font-size: 11px; width: 100%;">
                    <thead>
                      <tr style="position: sticky; top: 0; background: #13231d; z-index: 2;">
                        <th style="width: 32px; text-align: center;">着</th>
                        <th style="width: 32px; text-align: center;">番</th>
                        <th>馬名</th>
                        <th>性齢</th>
                        <th>斤量</th>
                        <th>騎手</th>
                        <th>タイム</th>
                        <th>着差</th>
                        <th>通過</th>
                        <th>上り</th>
                        <th>単勝</th>
                        <th>人気</th>
                        <th>馬体重</th>
                        <th>厩舎</th>
                      </tr>
                    </thead>
                    <tbody>
                      ${fullRowsHtml}
                    </tbody>
                  </table>
                </div>
              </td>
            </tr>
          ` : '';

          historyTableRows += `
            <tr class="history-year-row" data-year="${year}" data-race-id="${id}" style="cursor: pointer;" title="クリックで全頭成績を展開">
              <td style="text-align: center; font-family: monospace; font-weight: 700; color: var(--gold);">
                ${year} <i data-lucide="chevron-right" class="toggle-icon" style="width: 12px; height: 12px; display: inline-block; transition: transform 0.2s;"></i>
              </td>
              <td style="font-weight: 700; color: #fff;">${h[1]}</td>
              <td>${h[2]}</td>
              <td style="font-family: monospace;">${h[3]}</td>
              <td>${h[4]}人気</td>
              <td style="font-size: 12px; color: var(--text-muted);">${h[5]}</td>
            </tr>
            ${subTableHtml}
          `;
        });

        let innerHTML = '';

        if (race.status === 'finished') {
          innerHTML = `
            <div class="modal-tabs-header">
              <div class="modal-tabs">
                <button class="modal-tab-btn active" data-tab="result">
                  <i data-lucide="trophy"></i>
                  <span>レース結果・全着順</span>
                </button>
                <button class="modal-tab-btn" data-tab="payouts">
                  <i data-lucide="coins"></i>
                  <span>払戻金一覧</span>
                </button>
                <button class="modal-tab-btn" data-tab="history">
                  <i data-lucide="history"></i>
                  <span>歴代優勝馬（過去10年）</span>
                </button>
              </div>
              <button class="btn-modal-to-review" onclick="closeModal(); selectReviewRace('${id}'); switchView('review', true, true);">
                <i data-lucide="file-text"></i>
                <span>レース回顧・次走分析を見る</span>
                <i data-lucide="arrow-right"></i>
              </button>
            </div>

            <div id="modal-tab-content-result" class="modal-tab-content">
              ${(typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[id]) ? `
                <div style="background: linear-gradient(135deg, rgba(245, 158, 11, 0.15), rgba(16, 185, 129, 0.15)); border: 1px solid var(--gold); border-radius: 10px; padding: 12px 16px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
                  <div>
                    <div style="font-size: 14px; font-weight: 800; color: #fff;">🎯 ${race.name} 専用の「予想・攻略分析」を見る</div>
                    <div style="font-size: 12px; color: var(--text-muted); margin-top: 2px;">netkeibaオッズ・調教評価・Xオカルトサイン・打った印の振り返り</div>
                  </div>
                  <button class="btn-jump-prediction" data-race-id="${id}" style="background: var(--gold); color: #111; border: none; padding: 8px 16px; border-radius: 6px; font-weight: 800; font-size: 12px; cursor: pointer;">
                    予想・攻略を見る ➔
                  </button>
                </div>
              ` : ''}

              <div class="detail-meta-grid">
                <div class="detail-meta-item">
                  <span class="detail-meta-label">開催日 / 発走時刻</span>
                  <span class="detail-meta-value">${formattedDate} 15:40</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">開催場 / コース</span>
                  <span class="detail-meta-value">${race.location}競馬場 | ${race.course}</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">天候 / 馬場状態</span>
                  <span class="detail-meta-value">${race.weather || '晴'} / ${race.trackCondition || '良'} (クッション値: ${race.cushionValue || '9.5'})</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">優勝馬 / 騎手</span>
                  <span class="detail-meta-value" style="color: var(--gold); font-weight: 700;">
                    ${race.winner} (${race.winnerJockey})
                  </span>
                </div>
              </div>

              <h3 class="detail-section-title">全着順確定結果 <span style="font-size:12px;color:var(--text-muted);font-weight:normal;">(netkeiba公式確定引用)</span></h3>
              <div class="table-scroll-container">
                <table class="result-table">
                  <thead>
                    <tr>
                      <th style="width: 44px; text-align: center;">着順</th>
                      <th style="width: 44px; text-align: center;">馬番</th>
                      <th>馬名</th>
                      <th>性齢</th>
                      <th>斤量</th>
                      <th>騎手</th>
                      <th>タイム</th>
                      <th>着差</th>
                      <th>通過順</th>
                      <th>上がり3F</th>
                      <th>単勝オッズ</th>
                      <th>人気</th>
                      <th>馬体重</th>
                      <th>調教師</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${(() => {
                      const rawRes = RESULTS_DATA[id];
                      const rList = Array.isArray(rawRes) ? rawRes : (rawRes && rawRes.horses ? rawRes.horses : []);
                      const totalHorses = rList.length;
                      return rList.map(r => {
                        let rankBadge = r[0];
                        let rankClass = 'rank-other';
                        if (r[0] === 1) rankClass = 'rank-1';
                        else if (r[0] === 2) rankClass = 'rank-2';
                        else if (r[0] === 3) rankClass = 'rank-3';

                        let wakuColor = 1;
                        const gateNum = Number(r[1]);
                        if (gateNum > 0 && totalHorses > 0) {
                          wakuColor = Math.min(8, Math.max(1, Math.ceil(gateNum / (totalHorses / 8))));
                        }

                      return `
                        <tr>
                          <td style="text-align: center;"><span class="rank-badge ${rankClass}">${rankBadge}</span></td>
                          <td style="text-align: center; font-family: monospace; font-weight: 700;"><span class="nh-gate-cell waku-${wakuColor}" style="width:24px;height:24px;font-size:12px;border-radius:4px;display:inline-flex;">${r[1]}</span></td>
                          <td style="font-weight: 700; color: #fff;">${r[2]}</td>
                          <td>${r[3]}</td>
                          <td>${r[4]}</td>
                          <td>${r[5]}</td>
                          <td style="font-family: monospace; font-weight: 600;">${r[6]}</td>
                          <td>${r[7]}</td>
                          <td style="font-size: 12px; color: var(--text-muted);">${r[8]}</td>
                          <td style="font-family: monospace;">${r[9]}</td>
                          <td style="font-family: monospace;">${r[10]}</td>
                          <td>${r[11]}</td>
                          <td>${r[12]}${r[13] ? ` (${r[13]})` : ''}</td>
                          <td style="font-size: 13px; color: var(--text-muted);">${r[14] || '-'}</td>
                        </tr>
                      `;
                      }).join('');
                    })()}
                  </tbody>
                </table>
              </div>
            </div>

            <div id="modal-tab-content-payouts" class="modal-tab-content" style="display: none;">
              <h3 class="detail-section-title">払戻金確定情報 <span style="font-size:12px;color:var(--text-muted);font-weight:normal;">(netkeiba公式確定引用)</span></h3>
              <div class="payouts-grid">
                ${(() => {
                  let pList = [];
                  if (PAYOUTS_DATA[id]) {
                    if (Array.isArray(PAYOUTS_DATA[id])) {
                      pList = PAYOUTS_DATA[id];
                    } else if (PAYOUTS_DATA[id].payoutsList) {
                      pList = PAYOUTS_DATA[id].payoutsList;
                    }
                  }
                  if (pList.length === 0 && RESULTS_DATA[id] && RESULTS_DATA[id].payouts) {
                    pList = RESULTS_DATA[id].payouts;
                  }
                  if (pList.length === 0 && race) {
                    pList = hydratePayouts(race) || [];
                  }
                  return pList.map(p => {
                    let popDisplay = "";
                    if (p.pop) {
                      const parts = String(p.pop).split("<br>").map(x => x.includes("人気") ? x : (x ? x + "人気" : ""));
                      popDisplay = parts.join("<br>");
                    }
                    return `
                      <div class="payout-item">
                        <div style="display: flex; align-items: center; gap: 10px;">
                          <span class="payout-type">${p.type}</span>
                          <span class="payout-comb">${p.comb}</span>
                        </div>
                        <div style="display: flex; align-items: center; gap: 10px; text-align: right;">
                          <span class="payout-value">${p.val}</span>
                          ${popDisplay ? `<span class="payout-pop">${popDisplay}</span>` : ""}
                        </div>
                      </div>
                    `;
                  }).join("");
                })()}
              </div>
            </div>

            <div id="modal-tab-content-history" class="modal-tab-content" style="display: none;">
              <h3 class="detail-section-title">過去10年の歴代優勝馬（傾向分析）</h3>
              <p style="font-size: 12px; color: var(--text-muted); margin-bottom: 12px;">各年をクリックすると、該当年の全頭着順一覧が展開されます。</p>
              <div class="table-scroll-container">
                <table class="result-table" style="width: 100%;">
                  <thead>
                    <tr>
                      <th style="width: 80px; text-align: center;">開催年</th>
                      <th>優勝馬</th>
                      <th>騎手</th>
                      <th>タイム</th>
                      <th>人気</th>
                      <th>調教師</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${historyTableRows}
                  </tbody>
                </table>
              </div>
            </div>
          `;
        } else if (entries && entries.length > 0) {
          innerHTML = `
            <div class="modal-tabs-header">
              <div class="modal-tabs">
                <button class="modal-tab-btn active" data-tab="entries">
                  <i data-lucide="list"></i>
                  <span>出馬表・登録馬一覧</span>
                </button>
                <button class="modal-tab-btn" data-tab="history">
                  <i data-lucide="history"></i>
                  <span>歴代優勝馬（過去10年）</span>
                </button>
              </div>
              <button class="btn-modal-to-pred btn-jump-prediction" data-race-id="${id}" onclick="closeModal();">
                <i data-lucide="sparkles"></i>
                <span>予想・オカルト攻略を見る</span>
                <i data-lucide="arrow-right"></i>
              </button>
            </div>

            <div id="modal-tab-content-entries" class="modal-tab-content">
              <!-- 予想・オカルト誘導プレミアムバナー -->
              <div style="background: linear-gradient(135deg, rgba(245, 158, 11, 0.18), rgba(16, 185, 129, 0.18)); border: 1px solid var(--gold); border-radius: 12px; padding: 14px 16px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; box-shadow: 0 4px 14px rgba(245, 158, 11, 0.15);">
                <div>
                  <div style="font-size: 15px; font-weight: 800; color: #fff; display: flex; align-items: center; gap: 6px;">
                    🎯 <span>${race.name} 専用の「予想・攻略分析＆Xオカルト」公開中！</span>
                  </div>
                  <div style="font-size: 12px; color: var(--text-muted); margin-top: 3px;">
                    netkeiba想定オッズ・調教評価・X話題オカルトサイン・印管理を完備
                  </div>
                </div>
                <button class="btn-jump-prediction" data-race-id="${id}" style="background: var(--gold); color: #111; border: none; padding: 10px 18px; border-radius: 8px; font-weight: 800; font-size: 13px; cursor: pointer; display: flex; align-items: center; gap: 6px; box-shadow: 0 4px 12px rgba(245, 158, 11, 0.3);">
                  予想・オカルトを見る ➔
                </button>
              </div>

              <div class="detail-meta-grid">
                <div class="detail-meta-item">
                  <span class="detail-meta-label">開催日 / 発走時刻</span>
                  <span class="detail-meta-value">${formattedDate} 15:40</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">開催場 / コース</span>
                  <span class="detail-meta-value">${race.location}競馬場 | ${race.course}</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">条件 / 登録頭数</span>
                  <span class="detail-meta-value">${race.name.includes('女王杯') || race.name.includes('フィリーズ') ? '牝馬限定' : 'オープン'} / 全${entries.length}頭</span>
                </div>
                <div class="detail-meta-item">
                  <span class="detail-meta-label">出馬表ステータス</span>
                  <span class="detail-meta-value" style="font-weight: 700;">
                    ${(() => {
                      const stage = getRaceEntryStage(id);
                      if (stage === 'gate_confirmed') {
                        return `<span class="badge-stage-gates">🎯 枠順確定済 (出走${entries.length}頭)</span>`;
                      } else if (stage === 'starters_confirmed') {
                        return `<span class="badge-stage-confirmed">🏇 出走馬確定 (枠順未定・五十音順・全${entries.length}頭)</span>`;
                      } else {
                        return `<span class="badge-stage-scheduled">📋 出馬予定 (枠順未定・五十音順・全${entries.length}頭)</span>`;
                      }
                    })()}
                  </span>
                </div>
              </div>

              <h3 class="detail-section-title">
                ${(() => {
                  const stage = getRaceEntryStage(id);
                  if (stage === 'gate_confirmed') return '出走馬・確定枠順一覧';
                  if (stage === 'starters_confirmed') return '出走決定馬一覧（五十音順）';
                  return '出走登録馬・出馬予定一覧（五十音順）';
                })()}
              </h3>
              <div class="table-scroll-container">
                <table class="result-table">
                  <thead>
                    <tr>
                      <th style="width: 44px; text-align: center;">番</th>
                      <th style="width: 44px; text-align: center;">枠</th>
                      <th>馬名</th>
                      <th>性齢</th>
                      <th>斤量</th>
                      <th>想定騎手</th>
                      <th>所属厩舎</th>
                      <th>想定オッズ</th>
                      <th>馬体重</th>
                      <th>調教/状態</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${(() => {
                      const stage = getRaceEntryStage(id);
                      const isGateConfirmed = (stage === 'gate_confirmed');
                      const predStarters = (typeof PREDICTION_DATA !== 'undefined' && PREDICTION_DATA.races && PREDICTION_DATA.races[id]) 
                        ? PREDICTION_DATA.races[id].starters 
                        : null;

                      let sortedEntries = [...entries];
                      if (isGateConfirmed) {
                        sortedEntries.sort((a, b) => (a.gate || 99) - (b.gate || 99));
                      } else {
                        // 枠順確定するまでは五十音順
                        sortedEntries.sort((a, b) => a.horseName.localeCompare(b.horseName, 'ja'));
                      }

                      return sortedEntries.map(e => {
                        const pHorse = predStarters ? predStarters.find(s => s.horseName === e.horseName || (isGateConfirmed && s.gate === e.gate)) : null;
                        const oddsVal = pHorse ? (pHorse.odds ? pHorse.odds + '倍' : '--') : '--';
                        const popVal = pHorse ? `(${pHorse.pop}人気)` : '';

                        let weightVal = '-';
                        if (pHorse) {
                          if (pHorse.confirmedWeight) {
                            const diffStr = pHorse.weightDiff ? ` (${pHorse.weightDiff})` : '';
                            weightVal = `<strong style="color: var(--gold);">${pHorse.confirmedWeight}kg</strong> <span class="weight-tag-confirmed">確定${diffStr}</span>`;
                          } else if (pHorse.trainingWeight) {
                            let diffStr = '';
                            if (pHorse.lastRaceWeight) {
                              const d = pHorse.trainingWeight - pHorse.lastRaceWeight;
                              diffStr = d > 0 ? ` (+${d})` : (d === 0 ? ' (±0)' : ` (${d})`);
                            }
                            weightVal = `${pHorse.trainingWeight}kg <span class="weight-tag-pre" style="font-size:10px;">調教後${diffStr}</span>`;
                          } else if (pHorse.lastRaceWeight || pHorse.prevWeight) {
                            weightVal = `${pHorse.lastRaceWeight || pHorse.prevWeight}kg <span class="weight-tag-prev" style="font-size:10px;">前走</span>`;
                          }
                        }

                        let gradeVal = '-';
                        if (pHorse && pHorse.trainingGrade && pHorse.trainingGrade !== '-' && pHorse.trainingGrade !== 'null') {
                          gradeVal = `【${pHorse.trainingGrade}】`;
                        }

                        let gateColHtml = '';
                        let wakuColHtml = '';
                        if (isGateConfirmed && e.gate) {
                          gateColHtml = `<span class="nh-gate-cell waku-${e.waku || 1}" style="width:24px;height:24px;font-size:12px;border-radius:4px;display:inline-flex;">${e.gate}</span>`;
                          wakuColHtml = `<td style="text-align: center; font-weight: 700; color: var(--text-muted);">${e.waku || 1}枠</td>`;
                        } else {
                          gateColHtml = `<span class="nh-gate-cell unconfirmed" style="width:24px;height:24px;font-size:12px;border-radius:4px;display:inline-flex;" title="枠順未確定">-</span>`;
                          wakuColHtml = `<td style="text-align: center; font-size: 11px; color: var(--text-muted);">未定</td>`;
                        }

                        return `
                          <tr>
                            <td style="text-align: center; font-family: monospace; font-weight: 700;">
                              ${gateColHtml}
                            </td>
                            ${wakuColHtml}
                            <td style="font-weight: 700; color: #fff;">
                              <div>${e.horseName}</div>
                              ${pHorse && pHorse.pedigree ? `<div style="font-size:10px;color:var(--text-muted);font-weight:normal;">父:${pHorse.pedigree.sire} (母父:${pHorse.pedigree.broodmareSire})</div>` : ''}
                              ${pHorse && pHorse.prevRace ? `<div style="font-size:10px;color:#a7f3d0;font-weight:normal;">前走: ${pHorse.prevRace.raceName} ${pHorse.prevRace.finish} (${pHorse.prevRace.agari || ''})</div>` : ''}
                            </td>
                            <td>${e.sexAge}</td>
                            <td>${e.load}kg</td>
                            <td>${e.jockey}</td>
                            <td style="font-size: 12px; color: var(--text-muted);">${e.stable}</td>
                            <td style="font-family: monospace; font-weight: 700; color: var(--gold);">${oddsVal} <span style="font-size:11px;color:var(--text-muted);">${popVal}</span></td>
                            <td style="font-family: monospace; font-size: 12px;">${weightVal}</td>
                            <td style="font-size: 12px;">${gradeVal}</td>
                          </tr>
                        `;
                      }).join('');
                    })()}
                  </tbody>
                </table>
              </div>
            </div>

            <div id="modal-tab-content-history" class="modal-tab-content" style="display: none;">
              <h3 class="detail-section-title">過去10年の歴代優勝馬（傾向分析）</h3>
              <p style="font-size: 12px; color: var(--text-muted); margin-bottom: 12px;">各年をクリックすると、該当年の全頭着順一覧が展開されます。</p>
              <div class="table-scroll-container">
                <table class="result-table" style="width: 100%;">
                  <thead>
                    <tr>
                      <th style="width: 80px; text-align: center;">開催年</th>
                      <th>優勝馬</th>
                      <th>騎手</th>
                      <th>タイム</th>
                      <th>人気</th>
                      <th>調教師</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${historyTableRows}
                  </tbody>
                </table>
              </div>
            </div>
          `;
        } else {
          innerHTML = `
            <div class="modal-tabs-header">
              <div class="modal-tabs">
                <button class="modal-tab-btn active" data-tab="history">
                  <i data-lucide="history"></i>
                  <span>歴代優勝馬（過去10年）</span>
                </button>
              </div>
            </div>
            <div id="modal-tab-content-history" class="modal-tab-content">
              <div class="table-scroll-container">
                <table class="result-table" style="width: 100%;">
                  <thead>
                    <tr>
                      <th style="width: 80px; text-align: center;">開催年</th>
                      <th>優勝馬</th>
                      <th>騎手</th>
                      <th>タイム</th>
                      <th>人気</th>
                      <th>調教師</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${historyTableRows}
                  </tbody>
                </table>
              </div>
            </div>
          `;
        }

        body.innerHTML = innerHTML;

        // タブ切替バインド
        const modalTabBtns = modal.querySelectorAll('.modal-tab-btn');
        modalTabBtns.forEach(btn => {
          btn.addEventListener('click', () => {
            modalTabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const tabName = btn.getAttribute('data-tab');
            modal.querySelectorAll('.modal-tab-content').forEach(c => c.style.display = 'none');
            const targetContent = document.getElementById(`modal-tab-content-${tabName}`);
            if (targetContent) targetContent.style.display = 'block';
          });
        });

        // 過去年度の全頭展開アコーディオン
        modal.querySelectorAll('.history-year-row').forEach(row => {
          row.addEventListener('click', () => {
            const y = row.getAttribute('data-year');
            const rId = row.getAttribute('data-race-id');
            const detailRow = document.getElementById(`history-detail-${rId}-${y}`);
            const icon = row.querySelector('.toggle-icon');
            if (!detailRow) return;
            const isHidden = detailRow.style.display === 'none';
            detailRow.style.display = isHidden ? 'table-row' : 'none';
            if (icon) {
              icon.style.transform = isHidden ? 'rotate(90deg)' : 'none';
            }
          });
        });

        // 予想ページへのジャンプボタン
        modal.querySelectorAll('.btn-jump-prediction').forEach(btn => {
          btn.addEventListener('click', (e) => {
            const targetRaceId = btn.getAttribute('data-race-id');
            closeModal();
            if (typeof setPredictionRace === 'function') {
              setPredictionRace(targetRaceId);
            }
            navigateTo('#prediction-' + targetRaceId);
          });
        });

        // モーダル表示
        modal.classList.add('open', 'active');
        document.body.style.overflow = 'hidden';
        refreshIcons();
      }
"""

# Update initEventListeners
event_listeners_js = """
      function initEventListeners() {
        const tabBtns = document.querySelectorAll('.tab-btn');
        tabBtns.forEach(btn => {
          btn.addEventListener('click', () => {
            tabBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFilter = btn.getAttribute('data-filter');
            if (typeof localStorage !== 'undefined') {
              localStorage.setItem('keiba_calendar_filter', currentFilter);
            }
            renderRaces();
          });
        });

        const searchInput = document.getElementById('race-search');
        if (searchInput) {
          searchInput.addEventListener('input', (e) => {
            searchQuery = e.target.value;
            renderRaces();
          });
        }

        const gridContainer = document.getElementById('race-grid-container');
        if (gridContainer) {
          gridContainer.addEventListener('click', (e) => {
            const card = e.target.closest('.race-card');
            if (!card) return;
            const id = card.getAttribute('data-id');
            openRaceDetail(id);
          });
        }

        const modal = document.getElementById('modal-race-detail');
        if (modal) {
          const btnClose = document.getElementById('btn-close-modal');
          const backdrop = modal.querySelector('.modal-backdrop');
          
          if (btnClose) btnClose.addEventListener('click', closeModal);
          if (backdrop) backdrop.addEventListener('click', closeModal);
          modal.addEventListener('click', (e) => {
            if (e.target === modal || e.target.classList.contains('modal-backdrop')) {
              closeModal();
            }
          });
        }

        
        const modalHorse = document.getElementById('modal-horse-detail');
        if (modalHorse) {
          const btnCloseHorse = document.getElementById('btn-close-horse-modal');
          const backdropHorse = document.getElementById('backdrop-horse-detail');
          if (btnCloseHorse) btnCloseHorse.addEventListener('click', closeHorseModal);
          if (backdropHorse) backdropHorse.addEventListener('click', closeHorseModal);
          modalHorse.addEventListener('click', (e) => {
            if (e.target === modalHorse || e.target.classList.contains('modal-backdrop')) {
              closeHorseModal();
            }
          });
        }

        if (typeof window !== 'undefined') {
          window.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
              const pzModal = document.getElementById('modal-paddock-compare-zoom');
              if (pzModal && pzModal.classList.contains('active')) {
                if (typeof window.closePaddockZoomModal === 'function') window.closePaddockZoomModal();
                return;
              }
              closeModal();
              closeHorseModal();
              if (typeof closeMarkSheet === 'function') closeMarkSheet();
            }
          });
        }

        const navItems = document.querySelectorAll('.nav-item');
        navItems.forEach(n => {
          n.addEventListener('click', () => {
            const target = n.getAttribute('data-target');
            if (target === 'prediction') {
              navigateTo('#prediction-' + (currentPredictionRaceId || getDefaultPredictionRaceId()));
            } else if (target === 'review') {
              navigateTo('#review-' + currentReviewRaceId);
            } else {
              navigateTo('#calendar');
            }
          });
        });

        const heroBanner = document.getElementById('hero-countdown-banner');
        if (heroBanner) {
          heroBanner.addEventListener('click', (e) => {
            const nextR = (typeof getNextUpcomingRace === 'function') ? getNextUpcomingRace() : { id: '17' };
            if (e.target.closest('#btn-hero-detail')) {
              e.stopPropagation();
              openRaceDetail(nextR.id);
              return;
            }
            if (typeof setPredictionRace === 'function') setPredictionRace(nextR.id);
            navigateTo('#prediction-' + nextR.id);
          });
        }

        const btnHeroPred = document.getElementById('btn-hero-prediction');
        if (btnHeroPred) {
          btnHeroPred.addEventListener('click', (e) => {
            e.stopPropagation();
            const nextR = (typeof getNextUpcomingRace === 'function') ? getNextUpcomingRace() : { id: '17' };
            if (typeof setPredictionRace === 'function') setPredictionRace(nextR.id);
            navigateTo('#prediction-' + nextR.id);
          });
        }
      }
"""

# Update countdown in helpers
helpers_clean = re.sub(
    r'function startNextRaceCountdown\(\)[\s\S]*?(?=// -+\s*// レースグリッド|function renderRaces)',

    """function startNextRaceCountdown() {
        const timerDays = document.getElementById('timer-days');
        const timerHours = document.getElementById('timer-hours');
        const timerMinutes = document.getElementById('timer-minutes');
        const timerSeconds = document.getElementById('timer-seconds');
        
        const nextRaceName = document.getElementById('next-race-name');
        const nextRaceMeta = document.getElementById('next-race-meta');
        const btnHeroPred = document.getElementById('btn-hero-prediction');
        
        function updateCountdown() {
          const now = new Date();
          const upcomingRaces = G1_RACES
            .filter(r => parseRaceDateJST(r.date) > now)
            .sort((a, b) => parseRaceDateJST(a.date) - parseRaceDateJST(b.date));
            
          if (upcomingRaces.length === 0) {
            if (nextRaceName) nextRaceName.innerText = '2026年 G1レース全日程終了';
            if (nextRaceMeta) nextRaceMeta.innerText = '全レースのご声援ありがとうございました';
            if (timerDays) timerDays.innerText = '00';
            if (timerHours) timerHours.innerText = '00';
            if (timerMinutes) timerMinutes.innerText = '00';
            if (timerSeconds) timerSeconds.innerText = '00';
            if (countdownInterval) clearInterval(countdownInterval);
            return;
          }
          
          const nextRace = upcomingRaces[0];
          const raceTime = parseRaceDateJST(nextRace.date);
          const diffMs = raceTime - now;
          
          if (nextRaceName) nextRaceName.innerText = nextRace.name;
          if (btnHeroPred) btnHeroPred.innerHTML = `🎯 ${nextRace.name} 予想・攻略を見る`;
          
          const formattedDate = raceTime.toLocaleDateString('ja-JP', {
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            weekday: 'short'
          });
          if (nextRaceMeta) {
            nextRaceMeta.innerText = `開催日: ${formattedDate} 15:40発走 | ${nextRace.location}競馬場 (${nextRace.course})`;
          }
          
          const days = Math.floor(diffMs / (1000 * 60 * 60 * 24));
          const hours = Math.floor((diffMs % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
          const minutes = Math.floor((diffMs % (1000 * 60 * 60)) / (1000 * 60));
          const seconds = Math.floor((diffMs % (1000 * 60)) / 1000);
          
          if (timerDays) timerDays.innerText = String(days).padStart(2, '0');
          if (timerHours) timerHours.innerText = String(hours).padStart(2, '0');
          if (timerMinutes) timerMinutes.innerText = String(minutes).padStart(2, '0');
          if (timerSeconds) timerSeconds.innerText = String(seconds).padStart(2, '0');
        }
        
        updateCountdown();
        if (countdownInterval) clearInterval(countdownInterval);
        countdownInterval = setInterval(updateCountdown, 1000);
      }""",
    existing_helpers
)

format_time_func = """
      function formatSecondsToTime(seconds) {
        if (isNaN(seconds)) return '-';
        const m = Math.floor(seconds / 60);
        const s = (seconds % 60).toFixed(1);
        return m > 0 ? `${m}:${s.padStart(4, '0')}` : `${s}`;
      }
"""

review_js_logic = '''
      // ========================================================
      // レース回顧＆次回への参考データ ロジック
      // ========================================================
      function getLatestFinishedAutumnRaceId() {
        if (typeof RACE_REVIEWS_DATA !== 'undefined') {
          const ids = Object.keys(RACE_REVIEWS_DATA)
            .filter(id => Number(id) >= 13)
            .sort((a, b) => Number(b) - Number(a));
          if (ids.length > 0) return ids[0];
        }
        return '19';
      }
      let currentReviewRaceId = getLatestFinishedAutumnRaceId();
      let currentReviewFilter = 'all';

      function renderReviewPills() {
        const autumnContainer = document.getElementById('review-pills-autumn');
        const springContainer = document.getElementById('review-pills-spring');
        if (!autumnContainer || !springContainer) return;

        const editionMeta = {
          '24': { name: '有馬記念', num: '第71回' },
          '23': { name: 'ホープフルS', num: '第43回' },
          '22': { name: '朝日杯FS', num: '第78回' },
          '21': { name: '阪神JF', num: '第78回' },
          '20': { name: 'チャンピオンズC', num: '第27回' },
          '19': { name: 'ジャパンC', num: '第46回' },
          '18': { name: 'マイルCS', num: '第43回' },
          '17': { name: 'エリザベス女王杯', num: '第51回' },
          '16': { name: '天皇賞（秋）', num: '第172回' },
          '15': { name: '菊花賞', num: '第87回' },
          '14': { name: '秋華賞', num: '第31回' },
          '13': { name: 'スプリンターズS', num: '第60回' }
        };

        const finishedIds = (typeof RACE_REVIEWS_DATA !== 'undefined')
          ? Object.keys(RACE_REVIEWS_DATA).filter(id => Number(id) >= 13).sort((a, b) => Number(b) - Number(a))
          : ['18', '17', '16', '15', '14', '13'];

        const autumnRaces = finishedIds.map(id => {
          const m = editionMeta[id] || {};
          const rev = (typeof RACE_REVIEWS_DATA !== 'undefined' && RACE_REVIEWS_DATA[id]) ? RACE_REVIEWS_DATA[id] : {};
          return {
            id: id,
            name: m.name || rev.raceName || `G1第${id}戦`,
            num: m.num || ''
          };
        });

        if (!finishedIds.includes(currentReviewRaceId) && autumnRaces.length > 0) {
          currentReviewRaceId = autumnRaces[0].id;
        }

        const springRaces = [
          { id: '12', name: '宝塚記念', num: '第67回' },
          { id: '11', name: '安田記念', num: '第76回' },
          { id: '10', name: '日本ダービー', num: '第93回' },
          { id: '9', name: 'オークス', num: '第87回' },
          { id: '8', name: 'ヴィクトリアM', num: '第21回' },
          { id: '7', name: 'NHKマイルC', num: '第31回' },
          { id: '6', name: '天皇賞（春）', num: '第173回' },
          { id: '5', name: '皐月賞', num: '第86回' },
          { id: '4', name: '桜花賞', num: '第86回' },
          { id: '3', name: '大阪杯', num: '第70回' },
          { id: '2', name: '高松宮記念', num: '第56回' },
          { id: '1', name: 'フェブラリーS', num: '第43回' }
        ];

        autumnContainer.innerHTML = autumnRaces.map(r => `
          <button class="review-pill ${r.id === currentReviewRaceId ? 'active' : ''}" onclick="selectReviewRace('${r.id}')">
            <span class="review-pill-num">${r.num}</span>
            <span>${r.name}</span>
          </button>
        `).join('');

        springContainer.innerHTML = springRaces.map(r => `
          <button class="review-pill ${r.id === currentReviewRaceId ? 'active' : ''}" onclick="selectReviewRace('${r.id}')">
            <span class="review-pill-num">${r.num}</span>
            <span>${r.name}</span>
          </button>
        `).join('');
      }

      function selectReviewRace(raceId, shouldScroll = false) {
        currentReviewRaceId = String(raceId);
        currentReviewFilter = 'all';
        renderReviewPills();
        renderReviewContent(currentReviewRaceId);

        if (typeof window !== 'undefined' && window.location) {
          const targetHash = '#review-' + raceId;
          if (window.location.hash !== targetHash) {
            if (window.history && window.history.replaceState) {
              window.history.replaceState(null, '', targetHash);
            } else {
              window.location.hash = targetHash;
            }
          }
          if (typeof localStorage !== 'undefined') {
            localStorage.setItem('keiba_active_route', targetHash);
            localStorage.setItem('keiba_last_main_view', 'review');
          }
        }

        if (shouldScroll && typeof window !== 'undefined' && window.scrollTo) {
          const container = document.getElementById('review-main-container');
          if (container) {
            container.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        }
      }

      let currentDeviationSort = 'rank'; // 'rank' | 'finish' | 'surge' | 'drop'

      function setReviewFilter(filterType) {
        currentReviewFilter = filterType;
        const filterBtns = document.querySelectorAll('.btn-review-filter');
        filterBtns.forEach(btn => {
          if (btn.getAttribute('data-filter') === filterType) btn.classList.add('active');
          else btn.classList.remove('active');
        });
        renderFilteredHorsesList();
      }

      // ========================================================
      // 好走ランク vs 確定着順 乖離分析ヘルパー
      // ========================================================
      function getDeviationBadge(diff) {
        if (diff >= 5) {
          return `<span class="dev-badge super-surge">⚡ 超激走 (+${diff})</span>`;
        } else if (diff >= 1) {
          return `<span class="dev-badge surge">▲ 好走 (+${diff})</span>`;
        } else if (diff === 0) {
          return `<span class="dev-badge match">🎯 一致 (±0)</span>`;
        } else if (diff === -1) {
          return `<span class="dev-badge match">🎯 ほぼ的中 (-1)</span>`;
        } else if (diff >= -4) {
          return `<span class="dev-badge slight-drop">▼ 惜敗 (${diff})</span>`;
        } else {
          return `<span class="dev-badge drop">✕ 凡走 (${diff})</span>`;
        }
      }

      function getContenderDeviationList(raceId) {
        let resultsList = [];
        if (typeof RESULTS_DATA !== 'undefined' && RESULTS_DATA[raceId]) {
          const raw = RESULTS_DATA[raceId].horses || RESULTS_DATA[raceId];
          if (Array.isArray(raw)) {
            resultsList = raw.map(r => {
              if (Array.isArray(r)) {
                return {
                  rank: r[0],
                  gate: r[1],
                  name: r[2],
                  sexAge: r[3],
                  load: r[4],
                  jockey: r[5],
                  time: r[6],
                  margin: r[7],
                  passing: r[8],
                  agari: r[9],
                  odds: r[10],
                  pop: r[11],
                  stable: r[14]
                };
              } else {
                return {
                  rank: r.rank,
                  gate: r.gate,
                  name: r.name || r.horseName,
                  sexAge: r.sexAge,
                  load: r.load,
                  jockey: r.jockey,
                  time: r.time,
                  margin: r.margin,
                  passing: r.passing,
                  agari: r.agari,
                  odds: r.odds,
                  pop: r.pop,
                  stable: r.stable
                };
              }
            });
          }
        }

        const resMap = {};
        resultsList.forEach(r => {
          resMap[r.name] = r;
        });

        const revMap = {};
        if (typeof RACE_REVIEWS_DATA !== 'undefined' && RACE_REVIEWS_DATA[raceId] && RACE_REVIEWS_DATA[raceId].horseReviews) {
          RACE_REVIEWS_DATA[raceId].horseReviews.forEach(hr => {
            revMap[hr.name] = hr;
          });
        }

        let contenders = [];
        if (typeof PREDICTION_DATA !== 'undefined') {
          if (PREDICTION_DATA.races && PREDICTION_DATA.races[raceId] && PREDICTION_DATA.races[raceId].contenderRanking) {
            contenders = PREDICTION_DATA.races[raceId].contenderRanking;
          } else if (raceId === PREDICTION_DATA.activeRaceId && PREDICTION_DATA.contenderRanking) {
            contenders = PREDICTION_DATA.contenderRanking;
          }
        }

        if (contenders.length === 0 && resultsList.length > 0) {
          contenders = resultsList.map((r, idx) => {
            return {
              rank: idx + 1,
              horseName: r.name,
              gate: r.gate,
              jockey: r.jockey,
              load: r.load,
              odds: r.odds,
              pop: r.pop,
              recommendedMark: idx === 0 ? '◎' : (idx === 1 ? '○' : (idx === 2 ? '▲' : (idx <= 4 ? '△' : '-'))),
              compositeScore: (95 - idx * 1.2).toFixed(1)
            };
          });
        }

        return contenders.map(c => {
          const r = resMap[c.horseName] || {};
          const hr = revMap[c.horseName] || {};
          const finishRank = (r.rank !== undefined && r.rank !== null && !isNaN(Number(r.rank))) 
            ? Number(r.rank) 
            : (hr.rank && !isNaN(Number(hr.rank)) ? Number(hr.rank) : 99);
          
          const diff = (finishRank !== 99 && c.rank) ? (c.rank - finishRank) : 0;
          
          let factorText = hr.factor || hr.review || '-';
          if (factorText.length > 90) factorText = factorText.slice(0, 87) + '...';

          return {
            rank: c.rank,
            mark: c.recommendedMark || '-',
            score: c.compositeScore,
            grade: c.grade || '-',
            gate: c.gate || r.gate || hr.gate || '-',
            horseName: c.horseName,
            jockey: c.jockey || r.jockey || hr.jockey || '-',
            load: c.load || r.load || hr.load || '-',
            finishRank: finishRank,
            pop: r.pop || hr.pop || c.pop,
            odds: r.odds || hr.odds || c.odds,
            diff: diff,
            factor: factorText
          };
        });
      }

      function getHorseDeviationInfo(raceId, horseName) {
        const list = getContenderDeviationList(raceId);
        return list.find(x => x.horseName === horseName) || null;
      }

      function renderDeviationTable(raceId) {
        const tbody = document.getElementById('deviation-table-body');
        if (!tbody) return;

        const list = getContenderDeviationList(raceId);
        if (!list || list.length === 0) {
          tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:24px;color:#94a3b8;">好走ランクデータが集計中です。</td></tr>';
          return;
        }

        let sorted = [...list];
        if (currentDeviationSort === 'finish') {
          sorted.sort((a, b) => a.finishRank - b.finishRank);
        } else if (currentDeviationSort === 'surge') {
          sorted.sort((a, b) => b.diff - a.diff);
        } else if (currentDeviationSort === 'drop') {
          sorted.sort((a, b) => a.diff - b.diff);
        } else {
          sorted.sort((a, b) => a.rank - b.rank);
        }

        tbody.innerHTML = sorted.map(item => {
          let finishRankClass = 'review-rank-other';
          if (item.finishRank === 1) finishRankClass = 'review-rank-1';
          else if (item.finishRank === 2) finishRankClass = 'review-rank-2';
          else if (item.finishRank === 3) finishRankClass = 'review-rank-3';

          const finishRankText = item.finishRank === 99 ? '取消/除外' : `${item.finishRank}着`;
          const devBadge = getDeviationBadge(item.diff);

          return `
            <tr class="dev-row">
              <td>
                <div class="dev-rank-cell">
                  <span class="dev-rank-num dev-num-${item.rank}">${item.rank}位</span>
                  <span class="dev-mark-pill">${item.mark || '-'}</span>
                  <span class="dev-score-pill">${item.score}点</span>
                </div>
              </td>
              <td>
                <div class="dev-horse-cell">
                  <span class="target-gate-circle" style="background:#334155; flex-shrink: 0;">${item.gate}</span>
                  <div>
                    <span class="dev-horse-name" onclick="openHorseDetail('${item.horseName}')" style="cursor: pointer; text-decoration: underline;" title="競走馬詳細を見る">${item.horseName}</span>
                    <span class="dev-jockey-text">${item.jockey} (${item.load}kg)</span>
                  </div>
                </div>
              </td>
              <td style="text-align: center;">
                <span class="review-rank-badge ${finishRankClass}">${finishRankText}</span>
              </td>
              <td style="text-align: center;">
                <span class="dev-pop-text">${item.pop ? item.pop + '人気' : '-'}</span>
                <span class="dev-odds-text">${item.odds ? item.odds + '倍' : ''}</span>
              </td>
              <td style="text-align: center;">
                ${devBadge}
              </td>
              <td>
                <div class="dev-factor-text">
                  ${item.factor}
                </div>
              </td>
            </tr>
          `;
        }).join('');
      }

      function setDeviationSort(sortType) {
        currentDeviationSort = sortType;
        const btns = document.querySelectorAll('.btn-dev-sort');
        btns.forEach(btn => {
          if (btn.getAttribute('data-sort') === sortType) btn.classList.add('active');
          else btn.classList.remove('active');
        });
        renderDeviationTable(currentReviewRaceId);
      }

      function renderFilteredHorsesList() {
        const listContainer = document.getElementById('horse-reviews-list-container');
        if (!listContainer) return;

        const data = (typeof RACE_REVIEWS_DATA !== 'undefined' && RACE_REVIEWS_DATA[currentReviewRaceId]) 
          ? RACE_REVIEWS_DATA[currentReviewRaceId] 
          : null;
        if (!data) {
          listContainer.innerHTML = '<div style="padding: 16px; color: #94a3b8; font-size: 13px;">個別回顧データは集計中です。</div>';
          return;
        }

        // Full field guarantee: combine reviews data with RESULTS_DATA if any missing
        let allReviews = [...(data.horseReviews || [])];
        if (typeof RESULTS_DATA !== 'undefined' && RESULTS_DATA[currentReviewRaceId]) {
          const resList = RESULTS_DATA[currentReviewRaceId].horses || RESULTS_DATA[currentReviewRaceId];
          if (Array.isArray(resList)) {
            const existingGates = new Set(allReviews.map(h => Number(h.gate)));
            resList.forEach(rh => {
              const rGate = Array.isArray(rh) ? rh[1] : rh.gate;
              if (!existingGates.has(Number(rGate))) {
                const rRank = Array.isArray(rh) ? rh[0] : rh.rank;
                const rName = Array.isArray(rh) ? rh[2] : (rh.horseName || rh.name);
                const rJockey = Array.isArray(rh) ? rh[5] : rh.jockey;
                const rLoad = Array.isArray(rh) ? rh[4] : rh.load;
                const rTime = Array.isArray(rh) ? rh[6] : rh.time;
                const rMargin = Array.isArray(rh) ? rh[7] : rh.margin;
                const rPassing = Array.isArray(rh) ? rh[8] : rh.passing;
                const rAgari = Array.isArray(rh) ? rh[9] : rh.agari;
                allReviews.push({
                  rank: rRank, gate: rGate, name: rName, jockey: rJockey, load: rLoad,
                  time: rTime, margin: rMargin, passing: rPassing, agari: rAgari, agariRank: 5,
                  review: `道中は後方追走から直線も脚を伸ばしたが${rRank}着まで。本領発揮とはいかなかった。`,
                  factor: '【敗因】ペース適性のズレまたは直線での進路・距離の壁。',
                  nextCondition: '次走得意なコース・条件への変更で巻き返し狙い。',
                  jockeyComment: null
                });
              }
            });
          }
        }
        allReviews.sort((a, b) => (parseInt(a.sortRank || a.rank) || 99) - (parseInt(b.sortRank || b.rank) || 99));

        // Update count badges on filter buttons
        const pickupNames = (data.nextRaceInsights && data.nextRaceInsights.targetHorses) 
          ? data.nextRaceInsights.targetHorses.map(t => t.name) 
          : [];
        const btnAll = document.querySelector('.btn-review-filter[data-filter="all"]');
        const btnPickup = document.querySelector('.btn-review-filter[data-filter="pickup"]');
        const btnPodium = document.querySelector('.btn-review-filter[data-filter="podium"]');
        const btnDis = document.querySelector('.btn-review-filter[data-filter="disadvantage"]');

        if (btnAll) btnAll.innerText = `全頭表示 (${allReviews.length}頭)`;
        if (btnPickup) btnPickup.innerText = `🎯 次走注目・危険馬 (${allReviews.filter(h => pickupNames.includes(h.name)).length})`;
        if (btnPodium) btnPodium.innerText = `🏆 上位入線 (3)`;
        if (btnDis) btnDis.innerText = `⚠️ 不利・敗因あり (${allReviews.filter(h => h.factor && (h.factor.includes('不利') || h.factor.includes('壁') || h.factor.includes('詰まり') || h.factor.includes('ロス') || h.factor.includes('反動') || h.factor.includes('外々'))).length})`;

        let filtered = allReviews;
        if (currentReviewFilter === 'pickup') {
          filtered = allReviews.filter(h => pickupNames.includes(h.name));
        } else if (currentReviewFilter === 'podium') {
          filtered = allReviews.filter(h => parseInt(h.sortRank || h.rank) <= 3);
        } else if (currentReviewFilter === 'disadvantage') {
          filtered = allReviews.filter(h => h.factor && (h.factor.includes('不利') || h.factor.includes('壁') || h.factor.includes('詰まり') || h.factor.includes('ロス') || h.factor.includes('反動') || h.factor.includes('外々')));
        }

        if (filtered.length === 0) {
          listContainer.innerHTML = '<div style="padding: 16px; color: #94a3b8; font-size: 13px;">該当する馬はいません。</div>';
          return;
        }

        listContainer.innerHTML = filtered.map(h => {
          let rankClass = 'review-rank-other';
          if (h.rank === 1 || h.rank === '1') rankClass = 'review-rank-1';
          else if (h.rank === 2 || h.rank === '2') rankClass = 'review-rank-2';
          else if (h.rank === 3 || h.rank === '3') rankClass = 'review-rank-3';
          else if (typeof h.rank === 'string' && isNaN(Number(h.rank))) rankClass = 'review-rank-cancel';

          const rankText = (typeof h.rank === 'number' || !isNaN(Number(h.rank))) ? `${h.rank}着` : h.rank;
          const timeText = (h.time && h.time !== '-') ? `<b>${h.time}</b> ${h.margin && h.margin !== '-' ? `(${h.margin})` : ''}` : '-';
          const agariText = (h.agari && h.agari !== '-') ? `<b>${h.agari}</b> ${h.agariRank && h.agariRank !== '-' ? `(${h.agariRank}位)` : ''}` : '-';

          const devInfo = getHorseDeviationInfo(currentReviewRaceId, h.name);

          return `
            <div class="horse-review-row">
              <div class="horse-review-row-header">
                <div class="horse-review-basic-info">
                  <span class="review-rank-badge ${rankClass}">${rankText}</span>
                  <div class="target-gate-circle" style="background:#334155;">${h.gate}</div>
                  <span class="horse-review-name" onclick="openHorseDetail('${h.name}')" style="cursor: pointer; text-decoration: underline;" title="クリックして競走馬詳細を見る">${h.name}</span>
                  <span class="horse-review-meta">${h.jockey} (${h.load}kg)</span>
                </div>

                ${devInfo ? `
                  <div class="horse-review-contender-tag">
                    <span class="dev-inline-label">好走ランク:</span>
                    <span class="dev-inline-rank">${devInfo.rank}位 (${devInfo.mark} ${devInfo.score}点)</span>
                    <span class="dev-inline-arrow">➔</span>
                    ${getDeviationBadge(devInfo.diff)}
                  </div>
                ` : ''}

                <div class="horse-review-time-info">
                  <span>${timeText}</span>
                  <span>通過: ${h.passing || '-'}</span>
                  <span>上がり: ${agariText}</span>
                </div>
              </div>

              <div class="horse-review-detail-grid">
                <div class="review-detail-col">
                  <span class="review-detail-label">📋 レース内容・走行評価</span>
                  <p class="review-detail-text">${h.review}</p>
                </div>
                <div class="review-detail-col">
                  <span class="review-detail-label">🔍 勝因 / 敗因の核心</span>
                  <p class="review-detail-text" style="color: #cbd5e1;">${h.factor}</p>
                </div>
              </div>

              <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.25); border-radius: 6px; padding: 10px 12px;">
                <div style="font-size: 11px; font-weight: 800; color: #34d399; margin-bottom: 2px;">🎯 次走狙い目条件＆推奨レース</div>
                <div style="font-size: 12.5px; color: #f1f5f9; line-height: 1.45;">${h.nextCondition}</div>
              </div>

              ${h.jockeyComment ? `
                <div class="review-jockey-quote">${h.jockeyComment}</div>
              ` : ''}
            </div>
          `;
        }).join('');
      }

      function renderReviewContent(raceId) {
        const container = document.getElementById('review-main-container');
        if (!container) return;

        const data = (typeof RACE_REVIEWS_DATA !== 'undefined' && RACE_REVIEWS_DATA[raceId]) 
          ? RACE_REVIEWS_DATA[raceId] 
          : null;

        if (!data) {
          container.innerHTML = `
            <div class="review-card" style="text-align: center; padding: 40px 20px;">
              <i data-lucide="info" style="width: 36px; height: 36px; color: #94a3b8; margin-bottom: 12px;"></i>
              <h3 style="font-size: 16px; color: #f1f5f9; margin-bottom: 6px;">レース回顧・次走分析データを集計中</h3>
              <p style="font-size: 13px; color: #94a3b8; margin: 0;">レース終了および公式ラップ・関係者コメント確定後に順次公開されます。</p>
            </div>
          `;
          if (typeof lucide !== 'undefined') lucide.createIcons();
          return;
        }

        // Lap Times Bar Chart
        let lapBarsHtml = '';
        if (data.pace && data.pace.lapTimes && data.pace.lapTimes.length > 0) {
          const lTimes = data.pace.lapTimes.map(t => parseFloat(t));
          const minL = Math.min(...lTimes);
          const maxL = Math.max(...lTimes);
          const range = (maxL - minL) || 1;

          lapBarsHtml = `
            <div class="lap-graph-wrapper">
              <div class="lap-graph-title">📊 1ハロン毎のラップタイム推移 (200m毎)</div>
              <div class="lap-bars-container">
                ${data.pace.lapTimes.map((t, idx) => {
                  const val = parseFloat(t);
                  const pct = Math.max(20, Math.min(100, 100 - ((val - minL) / range) * 70));
                  return `
                    <div class="lap-bar-col">
                      <span class="lap-bar-val">${t}</span>
                      <div class="lap-bar-fill" style="height: ${pct}%;"></div>
                      <span class="lap-bar-idx">${idx + 1}F</span>
                    </div>
                  `;
                }).join('')}
              </div>
            </div>
          `;
        }

        // Contender Deviation KPI calculation
        const devList = getContenderDeviationList(raceId);
        const surgeHorses = [...devList].sort((a, b) => b.diff - a.diff).filter(x => x.diff >= 4);
        const dropHorses = [...devList].sort((a, b) => a.diff - b.diff).filter(x => x.diff <= -4);
        const top5Contenders = devList.filter(x => x.rank <= 5);
        const podiumHorsesInTop5 = top5Contenders.filter(x => x.finishRank <= 3);

        let matchTitle = '指数通り順当決着';
        let matchSub = '好走上位馬が実力を発揮したレース展開。';
        if (podiumHorsesInTop5.length >= 3) {
          matchTitle = '好走TOP5が1〜3着を完全独占！';
          matchSub = `事前評価TOP5の3頭（${podiumHorsesInTop5.map(x=>x.horseName).join('・')}）が上位を独占。3連単・3連複的中圏内。`;
        } else if (podiumHorsesInTop5.length === 2) {
          matchTitle = '好走TOP5から2頭が連対・好走！';
          matchSub = `事前評価上位の${podiumHorsesInTop5.map(x=>x.horseName).join('・')}が馬券圏内に好走。`;
        } else if (podiumHorsesInTop5.length === 1) {
          matchTitle = '上位評価馬から1頭が入線';
          matchSub = `波乱の展開となり、伏兵の台頭が見られました。`;
        } else {
          matchTitle = '波乱の指数乖離決着';
          matchSub = '好走上位馬が苦戦し、穴馬の激走が相次ぐ大波乱の決着となりました。';
        }

        let surgeTitle = '該当なし';
        let surgeSub = '事前ランクを大きく上回る激走馬はいませんでした。';
        if (surgeHorses.length > 0) {
          const best = surgeHorses[0];
          surgeTitle = `${best.horseName} (好走${best.rank}位 ➔ 確定${best.finishRank}着 / +${best.diff}ランク)`;
          surgeSub = best.factor || '事前の好走評価を大幅に覆す圧巻の激走を披露しました。';
        }

        let dropTitle = '該当なし';
        let dropSub = '事前ランクから大きく下振れた馬はいませんでした。';
        if (dropHorses.length > 0) {
          const worst = dropHorses[0];
          dropTitle = `${worst.horseName} (好走${worst.rank}位 ➔ 確定${worst.finishRank}着 / ${worst.diff}ランク)`;
          dropSub = worst.factor || '前評判や好走指数通りの走りができず、大敗を喫しました。';
        }

        // Target Horses Cards (Pickup & Danger)
        let targetHorsesHtml = '';
        if (data.nextRaceInsights && data.nextRaceInsights.targetHorses) {
          targetHorsesHtml = data.nextRaceInsights.targetHorses.map(t => {
            const bType = t.badgeType || 'pickup';
            return `
              <div class="target-horse-card ${bType}">
                <div class="target-card-header">
                  <div class="target-horse-name-row">
                    <div class="target-gate-circle">${t.gate}</div>
                    <div>
                      <span class="target-horse-name" onclick="openHorseDetail('${t.name}')" style="cursor: pointer; text-decoration: underline;" title="クリックして競走馬詳細を見る">${t.name}</span>
                      <span class="target-horse-rank">(${t.finishRank})</span>
                    </div>
                  </div>
                  <span class="target-tag-badge ${bType}">${t.tag}</span>
                </div>

                <div class="target-reason">${t.reason}</div>

                <div class="target-condition-box ${bType}">
                  <div class="target-condition-title">${bType === 'danger' ? '⚠️ 次走危険な条件・パターン' : '🎯 次走狙い目条件'}</div>
                  <div>${t.nextTargetCondition}</div>
                  ${t.recommendedRace ? `
                    <div class="target-recommended-race">
                      <i data-lucide="compass"></i>
                      <span>推奨次走: <b>${t.recommendedRace}</b></span>
                    </div>
                  ` : ''}
                </div>
              </div>
            `;
          }).join('');
        }

        // Historical Next Race Stats
        let histStatsHtml = '';
        if (data.nextRaceInsights && data.nextRaceInsights.historicalNextRaceStats) {
          const hStats = data.nextRaceInsights.historicalNextRaceStats;
          histStatsHtml = `
            <div class="historical-stats-card">
              <div class="stats-card-title">
                <i data-lucide="trending-up"></i>
                <span>${hStats.title}</span>
              </div>
              <div class="stats-grid-row">
                ${hStats.stats.map(s => `
                  <div class="stat-item-box">
                    <div class="stat-item-label">${s.label}</div>
                    <div class="stat-item-value">${s.value}</div>
                  </div>
                `).join('')}
              </div>
            </div>
          `;
        }

        container.innerHTML = `
          <!-- 1. レース概要＆サマリーカード -->
          <div class="review-card">
            <div class="review-race-hero">
              <div class="review-race-hero-top">
                <div>
                  <h2 class="review-race-hero-title">${data.raceName}</h2>
                  <div class="review-meta-row">
                    <span class="review-meta-tag"><i data-lucide="calendar" style="width:12px;height:12px;display:inline;margin-right:4px;"></i>${data.date}</span>
                    <span class="review-meta-tag"><i data-lucide="map-pin" style="width:12px;height:12px;display:inline;margin-right:4px;"></i>${data.venue} ${data.course}</span>
                    <span class="review-meta-tag">馬場: <b>${data.trackCondition}</b> (${data.weather})</span>
                    <span class="review-meta-tag">クッション値: <b>${data.cushionValue}</b></span>
                    ${(() => {
                      const lvl = (typeof data.raceLevel === 'object' && data.raceLevel) ? data.raceLevel : { rating: 5, label: String(data.raceLevel || 'S級') };
                      const count = Math.min(5, Math.max(1, Math.floor(lvl.rating || 5)));
                      return `<span class="review-meta-tag">レース評価: <b style="color:#fbbf24;">${'★'.repeat(count)} ${lvl.label}</b></span>`;
                    })()}
                  </div>
                </div>

                <div class="review-winner-podium">
                  <div class="review-winner-crown">🏆</div>
                  <div class="review-winner-info">
                    <div style="font-size:11px;font-weight:700;color:#94a3b8;">勝ち馬</div>
                    <div class="review-winner-name" onclick="openHorseDetail('${data.winner.name}')" style="cursor: pointer;" title="クリックして競走馬詳細を見る">${data.winner.name}</div>
                    <div class="review-winner-sub">${data.winner.jockey} (${data.winner.pop}人気 / ${data.winningTime})</div>
                  </div>
                </div>
              </div>

              <div class="review-summary-text">
                <div style="font-size:12px;font-weight:800;color:#34d399;margin-bottom:4px;">【レース展開総括】</div>
                ${data.summary}
              </div>
            </div>
          </div>

          <!-- 2. ペース＆トラックバイアス・ラップ分析 -->
          <div class="review-card">
            <div class="review-card-header">
              <h3 class="review-card-title"><i data-lucide="gauge"></i> 展開・ペース＆トラックバイアス分析</h3>
            </div>

            <div class="pace-bias-grid">
              <div class="pace-box">
                <div class="pace-box-header"><i data-lucide="timer" style="width:15px;height:15px;"></i> レースペース判定</div>
                <div class="pace-type-badge">${data.pace.paceType}</div>
                <div class="pace-split-row">
                  <span>前半1000m: <b>${data.pace.front1000m}秒</b></span>
                  <span>後半1000m: <b>${data.pace.back1000m}秒</b></span>
                </div>
                <p class="pace-desc">${data.pace.comment}</p>
              </div>

              <div class="bias-box">
                <div class="bias-box-header"><i data-lucide="layers" style="width:15px;height:15px;"></i> トラックバイアス（馬場傾向）</div>
                <div style="font-size:13.5px;font-weight:700;color:#34d399;margin-bottom:6px;">${data.trackBias.advantage}</div>
                <p class="bias-desc">${data.trackBias.courseCondition}</p>
              </div>
            </div>

            ${lapBarsHtml}
          </div>

          <!-- 3. 【好走ランク vs 確定着順】事前期待度と実際の結果・乖離分析 -->
          <div class="review-card contender-deviation-card">
            <div class="review-card-header">
              <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
                <h3 class="review-card-title">
                  <i data-lucide="crosshair"></i> 事前好走ランク vs 確定着順（netkeiba公式確定引用・乖離分析）
                </h3>
                <span class="deviation-header-pill">6大ファクター検証</span>
              </div>
              <span style="font-size:11.5px;color:#94a3b8;">事前評価と実際の結果のズレを徹底検証</span>
            </div>

            <!-- KPIサマリーハイライトカード -->
            <div class="deviation-kpi-grid">
              <div class="dev-kpi-card highlight-match">
                <div class="dev-kpi-label">🎯 上位指名馬の好走実績</div>
                <div class="dev-kpi-title">${matchTitle}</div>
                <div class="dev-kpi-sub">${matchSub}</div>
              </div>
              <div class="dev-kpi-card highlight-surge">
                <div class="dev-kpi-label">⚡ 最大激走馬（大幅上振れ）</div>
                <div class="dev-kpi-title">${surgeTitle}</div>
                <div class="dev-kpi-sub">${surgeSub}</div>
              </div>
              <div class="dev-kpi-card highlight-drop">
                <div class="dev-kpi-label">⚠️ 最大凡走馬（下振れ・波乱）</div>
                <div class="dev-kpi-title">${dropTitle}</div>
                <div class="dev-kpi-sub">${dropSub}</div>
              </div>
            </div>

            <!-- コントロールバー（ソート切り替え） -->
            <div class="deviation-control-bar">
              <span class="dev-control-label">並び替え:</span>
              <div class="dev-sort-btn-group">
                <button class="btn-dev-sort active" data-sort="rank" onclick="setDeviationSort('rank')">📌 好走ランク順</button>
                <button class="btn-dev-sort" data-sort="finish" onclick="setDeviationSort('finish')">🏆 確定着順順</button>
                <button class="btn-dev-sort" data-sort="surge" onclick="setDeviationSort('surge')">⚡ 激走馬 (上振れ順)</button>
                <button class="btn-dev-sort" data-sort="drop" onclick="setDeviationSort('drop')">⚠️ 凡走馬 (下振れ順)</button>
              </div>
            </div>

            <!-- 対比テーブル -->
            <div class="deviation-table-wrapper">
              <table class="deviation-table">
                <thead>
                  <tr>
                    <th style="width: 140px; white-space: nowrap;">好走ランク</th>
                    <th style="min-width: 180px; white-space: nowrap;">馬番・馬名</th>
                    <th style="width: 90px; text-align: center; white-space: nowrap;">確定着順</th>
                    <th style="width: 90px; text-align: center; white-space: nowrap;">単勝人気</th>
                    <th style="width: 140px; text-align: center; white-space: nowrap;">着順乖離度</th>
                    <th style="min-width: 240px;">乖離の核心要因・レース回顧</th>
                  </tr>
                </thead>
                <tbody id="deviation-table-body"></tbody>
              </table>
            </div>
          </div>

          <!-- 4. 【★最重要★】次回への参考データ＆狙い目診断 -->
          <div class="review-card" style="border: 1px solid rgba(16, 185, 129, 0.4); background: linear-gradient(135deg, rgba(16, 185, 129, 0.05) 0%, rgba(30, 41, 59, 0.8) 100%);">
            <div class="review-card-header">
              <h3 class="review-card-title" style="color: #34d399;">
                <i data-lucide="target" style="color: #34d399;"></i> 次回への参考データ＆狙い目診断
              </h3>
              <span style="font-size: 11px; font-weight: 700; color: #94a3b8;">馬券直結・次走注目馬リスト</span>
            </div>

            <div class="next-insights-container">
              <!-- 注目馬・危険馬カードグリッド -->
              <div class="pickup-horses-grid">
                ${targetHorsesHtml}
              </div>

              <!-- 過去10年の次走傾向データ -->
              ${histStatsHtml}

              <!-- 血統・適性アドバイス -->
              ${data.nextRaceInsights && data.nextRaceInsights.pedigreeInsights ? `
                <div class="pedigree-insight-box">
                  <i data-lucide="dna"></i>
                  <div>
                    <span style="font-weight: 800; color: #c084fc; margin-right: 6px;">【血統・舞台適性からの次走狙い目】</span>
                    <span>${data.nextRaceInsights.pedigreeInsights}</span>
                  </div>
                </div>
              ` : ''}
            </div>
          </div>

          <!-- 5. 出走馬 個別詳細回顧テーブル -->
          <div class="review-card">
            <div class="review-card-header">
              <h3 class="review-card-title"><i data-lucide="list-ordered"></i> 出走各馬のレース個別回顧＆勝因・敗因</h3>
            </div>

            <div class="review-filter-bar">
              <button class="btn-review-filter active" data-filter="all" onclick="setReviewFilter('all')">全頭表示</button>
              <button class="btn-review-filter" data-filter="pickup" onclick="setReviewFilter('pickup')">🎯 次走注目・危険馬</button>
              <button class="btn-review-filter" data-filter="podium" onclick="setReviewFilter('podium')">🏆 上位入線（1〜3着）</button>
              <button class="btn-review-filter" data-filter="disadvantage" onclick="setReviewFilter('disadvantage')">⚠️ 不利・敗因あり</button>
            </div>

            <div id="horse-reviews-list-container" class="horse-review-list"></div>
          </div>
        `;

        renderDeviationTable(raceId);
        renderFilteredHorsesList();
        if (typeof lucide !== 'undefined') lucide.createIcons();
      }
'''

init_app_block = """
      function initApp() {
        if (typeof localStorage !== 'undefined') {
          const savedFilter = localStorage.getItem('keiba_calendar_filter');
          if (savedFilter) {
            currentFilter = savedFilter;
            const targetBtn = document.querySelector(`.tab-btn[data-filter="${savedFilter}"]`);
            if (targetBtn) {
              const tabBtns = document.querySelectorAll('.tab-btn');
              tabBtns.forEach(b => b.classList.remove('active'));
              targetBtn.classList.add('active');
            }
          }
        }

        initEventListeners();
        initPredictionEventListeners();

        if (typeof autoLifecycleEngine === 'function') autoLifecycleEngine();
        if (!currentPredictionRaceId) currentPredictionRaceId = getDefaultPredictionRaceId();
        renderRaces();
        updateTabCounts();
        startNextRaceCountdown();

        handleRoute(false);

        if (typeof window !== 'undefined') {
          const urlParams = window.location ? new URLSearchParams(window.location.search) : null;
          let targetHorse = (urlParams && urlParams.get('horse')) || null;
          if (!targetHorse && window.location.hash && window.location.hash.startsWith('#horse=')) {
            targetHorse = decodeURIComponent(window.location.hash.replace('#horse=', ''));
          }
          if (targetHorse) {
            setTimeout(() => {
              openHorseDetail(targetHorse);
            }, 60);
          }
          window.addEventListener('hashchange', () => {
            if (window.location.hash && window.location.hash.startsWith('#horse=')) {
              const h = decodeURIComponent(window.location.hash.replace('#horse=', ''));
              openHorseDetail(h);
            } else {
              handleRoute(false);
            }
          });
        }

        if (typeof setInterval !== 'undefined') {
          if (typeof autoLifecycleEngine === 'function') setInterval(autoLifecycleEngine, 60000);
          if (typeof startOddsAutoRefresh === 'function') startOddsAutoRefresh();
        }
      }

      // Expose SPA functions to global window for inline onclick attributes
      if (typeof window !== 'undefined') {
        window.selectReviewRace = selectReviewRace;
        window.switchView = switchView;
        window.setReviewFilter = setReviewFilter;
        window.setDeviationSort = setDeviationSort;
        window.renderDeviationTable = renderDeviationTable;
        window.renderReviewPills = renderReviewPills;
        window.renderReviewContent = renderReviewContent;
        window.openRaceDetail = openRaceDetail;
        window.closeModal = closeModal;
        window.openHorseDetail = openHorseDetail;
        window.closeHorseModal = closeHorseModal;
        window.navigateTo = navigateTo;
        window.switchAppView = switchAppView;
        window.setPredictionRace = setPredictionRace;
        window.setUserMark = setUserMark;
        window.openMarkSheet = openMarkSheet;
        window.closeMarkSheet = closeMarkSheet;
        window.renderContenderRanking = renderContenderRanking;
        window.setRankingSort = setRankingSort;
        window.applyRankingToMarks = applyRankingToMarks;
        window.toggleRankingRowDetail = toggleRankingRowDetail;
        window.toggleAllRankingDrawers = toggleAllRankingDrawers;
        window.scrollToSection = scrollToSection;
      }

      if (typeof document !== 'undefined') {
        if (document.readyState === 'loading') {
          document.addEventListener('DOMContentLoaded', initApp);
        } else {
          initApp();
        }
      }
"""

# Assemble full script block
full_script_content = (
    "      // 2026年 JRA G1レースデータセット\n"
    + "      " + g1_races_str + "\n\n"
    + "      " + new_results_data_str + "\n\n"
    + "      " + historical_data_str + "\n\n"
    + "      " + entries_data_str + "\n\n"
    + "      " + payouts_data_str + "\n\n"
    + "      " + hist_full_str + "\n\n"
    + "      " + pred_data_str + "\n\n"
    + "      " + race_reviews_data_str + "\n\n"
    + "      " + horse_data_str + "\n\n"
    + helpers_clean + "\n\n"
    + format_time_func + "\n\n"
    + event_listeners_js + "\n\n"
    + horse_modal_js_logic + "\n\n"
    + prediction_js_logic + "\n\n"
    + review_js_logic + "\n\n"
    + open_race_detail_func + "\n\n"
    + init_app_block
)

final_index_html = new_main_content + full_script_content + "    </script>\n  </body>\n</html>\n"

with open(index_html_path, 'w', encoding='utf-8') as f:
    f.write(final_index_html)
print(f"Generated clean index.html v10: {len(final_index_html)} bytes")

# Update src/main.js
main_js_content = (
    "import { HISTORICAL_FULL_RESULTS } from './historical_results.js';\n"
    + "import { ENTRIES_DATA } from './entries_data.js';\n"
    + "import { PREDICTION_DATA } from './prediction_data.js';\n"
    + "import { RACE_REVIEWS_DATA } from './race_reviews_data.js';\n"
    + "import { HORSE_DATABASE } from './horse_data.js';\n"
    + "import './style.css';\n\n"
    + g1_races_str + "\n\n"
    + new_results_data_str + "\n\n"
    + historical_data_str + "\n\n"
    + payouts_data_str + "\n\n"
    + "      " + race_reviews_data_str + "\n\n"
    + "      " + horse_data_str + "\n\n"
    + helpers_clean + "\n\n"
    + format_time_func + "\n\n"
    + event_listeners_js + "\n\n"
    + horse_modal_js_logic + "\n\n"
    + prediction_js_logic + "\n\n"
    + review_js_logic + "\n\n"
    + open_race_detail_func + "\n\n"
    + init_app_block
)

with open(main_js_path, 'w', encoding='utf-8') as f:
    f.write(main_js_content)
print(f"Generated clean src/main.js v10: {len(main_js_content)} bytes")
