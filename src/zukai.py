# -*- coding: utf-8 -*-
"""図解タブの中身。(タイトル, 条文・出典, HTML) のリスト。

HTML は build.py がそのまま埋め込む（エスケープしない）。
クラス名は build.py の CSS（.zk 以下）に合わせること。
"""

ZUKAI_CSS = r"""
.zk{font-size:14px;line-height:1.65}
.zk p{margin:6px 0}
.zk .lab{font-size:12px;font-weight:700;color:#2b5b86;margin:14px 0 4px}
.zk .sbar{display:flex;min-height:54px;border:2px solid #12324f;border-radius:6px;overflow:hidden;margin:6px 0}
.zk .sbar>div{min-width:0;padding:6px 8px;font-size:11.5px;line-height:1.3;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.zk .sbar b{font-size:13.5px}
.zk .c1{background:#12324f;color:#fff}.zk .c2{background:#c8892a;color:#fff}
.zk .c3{background:#dfe6ee;color:#1b1f24}.zk .c4{background:#f3f5f7;color:#6b7684}
.zk .cr{background:#c0392b;color:#fff}
.zk .eq{font-size:12px;color:#6b7684;margin:0 0 6px}
.zk .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:8px;margin:8px 0}
.zk .box{border:1px solid #e3e7ec;border-top:4px solid #12324f;border-radius:8px;padding:9px 11px;background:#fbfcfd;min-width:0}
.zk .box.r{border-top-color:#c0392b}.zk .box.g{border-top-color:#c8892a}.zk .box.s{border-top-color:#9aa6b2}
.zk .box h4{margin:0 0 3px;font-size:13.5px}
.zk .box ul,.zk .box ol{margin:4px 0 0;padding-left:1.2em;font-size:13px}
.zk .box li{margin:2px 0}
.zk .k{font-size:22px;font-weight:800;color:#12324f;line-height:1.1}
.zk .box.r .k{color:#c0392b}
.zk .amt{display:block;color:#c0392b;font-weight:700}
.zk .line{position:relative;margin-top:22px}
.zk .half{position:absolute;top:-6px;bottom:-6px;border-left:3px dashed #c0392b}
.zk .half span{position:absolute;top:-16px;left:4px;font-size:11px;font-weight:700;color:#c0392b;white-space:nowrap}
.zk table{border-collapse:collapse;width:100%;font-size:13px;margin:6px 0}
.zk th,.zk td{text-align:left;padding:6px 6px;border-bottom:1px solid #e3e7ec;vertical-align:top}
.zk th{font-size:11.5px;color:#6b7684;border-bottom:2px solid #12324f}
.zk td.c{text-align:center}
.zk .x{color:#c0392b;font-weight:700}
.zk tr.hl td{background:#fdf1dd}
.zk .tw{overflow-x:auto}
.zk .flow{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.zk .flow>div{flex:1 1 130px;min-width:0;background:#f3f5f7;border-left:4px solid #12324f;border-radius:6px;padding:8px 10px;font-size:12.5px}
.zk .flow>div.r{border-left-color:#c0392b;background:#fdeeee}
.zk .flow b{display:block;font-size:13px}
.zk .cal{display:flex;gap:3px;margin:6px 0}
.zk .cal span{flex:1 1 0;min-width:0;text-align:center;padding:6px 2px;background:#f3f5f7;font-size:12px;font-weight:700;border-top:4px solid transparent;border-radius:4px}
.zk .cal span.in{background:#e8f0f8;border-top-color:#2b5b86}
.zk .cal span.key{background:#12324f;color:#fff}
.zk .cal span.gap{background:transparent;color:#9aa6b2}
.zk .cal small{display:block;font-weight:400;font-size:10.5px}
.zk .miss{background:#fdeeee;border-left:4px solid #c0392b;border-radius:6px;padding:8px 12px;margin:12px 0 0}
.zk .miss h4{margin:0 0 3px;color:#c0392b;font-size:12.5px}
.zk .miss ul{margin:0;padding-left:1.2em;font-size:13px}
.zk .miss li{margin:3px 0}
.zk-nav{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}
.zk-nav button{font-size:12px;padding:6px 11px;border:1px solid #c9d2dc;border-radius:999px;background:#fff;color:#12324f;cursor:pointer}
.zk-card{scroll-margin-top:160px}
"""

ZUKAI = [

# ---------------------------------------------------------------- 理論
("みなし役員：はじめて50%超で止める", "法令7・71　確認テスト第3回 第一問 問3（理論）", r"""
<p>同族会社の使用人で経営に従事している者が、3つの割合を順にくぐれるかで判定。乙社（発行済110株・自己株式10株）の例。</p>
<div class="lab">株主グループ（分母 110株 − 自己株式 10株 ＝ 100株）</div>
<div class="line"><div class="sbar">
<div class="c1" style="flex:51"><b>aグループ 51%</b>a40・b2・d4・丙社5</div>
<div class="c3" style="flex:12"><b>e 12%</b>e4・f8</div>
<div class="c4" style="flex:37">その他 37%</div>
</div><div class="half" style="left:50%"><span>50%</span></div></div>
<div class="grid">
<div class="box r"><div class="k">50%超</div><h4>第1順位から足して、はじめて50%超になったグループに属する</h4>aグループだけで51% → ここで止める。eグループは入らない</div>
<div class="box"><div class="k">10%超</div><h4>属するグループの所有割合が10%超</h4>aグループ51%</div>
<div class="box"><div class="k">5%超</div><h4>本人＋配偶者＋これらで50%超を持つ会社</h4>c：b2＋c0＋丙社5＝7%　d：4%</div>
</div>
<div class="tw"><table>
<tr><th>人</th><th>経営従事</th><th>50%超</th><th>10%超</th><th>5%超</th><th>判定</th></tr>
<tr><td>a（会長）</td><td class="c x">×</td><td class="c">−</td><td class="c">−</td><td class="c">−</td><td>該当しない</td></tr>
<tr><td>c</td><td class="c">○</td><td class="c">○</td><td class="c">○</td><td class="c">○ 7%</td><td>役員</td></tr>
<tr><td>d</td><td class="c">○</td><td class="c">○</td><td class="c">○</td><td class="c x">× 4%</td><td>使用人</td></tr>
<tr class="hl"><td>e</td><td class="c">○</td><td class="c x">×</td><td class="c">−</td><td class="c">−</td><td>使用人</td></tr>
</table></div>
<div class="miss"><h4>間違えたところ</h4><ul>
<li>e氏を○にした。51%＋12%と足し続けた → 51%になった時点で終わり</li>
<li>同族会社の判定（上位3グループ）と、50%超基準（はじめて50%超まで）は足す範囲が違う</li>
</ul></div>
"""),

("特別償却か税額控除か：どちらか一方だけ", "措法42の6・52の3　13-2／確認テスト第3回 第一問 問2", r"""
<div class="grid">
<div class="box s"><h4>入口</h4>新品の特定機械装置等を取得し、事業の用に供した<ul><li>機械装置は160万円以上</li><li>圧縮記帳をしたら<b>圧縮後</b>で判定（I機械 2,350,000−1,100,000＝1,250,000 → 該当せず）</li></ul></div>
<div class="box"><h4>特別償却を受ける</h4><ul><li>償却費で計上：普通償却費＋特別償却費</li><li>または<b>特別償却準備金</b>：特別償却に<b>代えて</b>、限度額以下を<b>損金経理</b>（決算確定日までの<b>剰余金の処分</b>を含む）で積立て → 損金算入</li><li>翌期以後に取崩し（耐用年数10年以上は84月）</li></ul></div>
<div class="box r"><h4>特別償却を受けない</h4><b>供用年度</b>の法人税額から、いずれか小さい金額を控除<ul><li>① 取得価額 × 7%</li><li>② 法人税額 × 20%</li><li>控除しきれない分は1年繰越し</li></ul></div>
</div>
<div class="lab">20%の枠は当期分と繰越分で分け合う（法人税額 1,000・当期分 150・繰越 120）</div>
<div class="sbar"><div class="c3" style="flex:1"><b>法人税額 × 20% ＝ 枠 200</b></div></div>
<div class="sbar"><div class="c1" style="flex:150"><b>当期分 150</b></div><div class="cr" style="flex:50"><b>繰越 50</b></div></div>
<p class="eq">繰越分は「枠200から当期分150を控除した<b>残額</b>」の50まで。（1,000−150）×20%＝170 は誤り</p>
<div class="miss"><h4>間違えたところ</h4><ul>
<li>(1) 特別償却を「受ける」とき → 「<b>受けない</b>」とき</li>
<li>(2)② 法人税額（(1)を控除した金額）×20% → 法人税額×20%（(1)の控除額を控除した<b>残額</b>）</li>
<li>(2) 開始の日から1年以前 → 開始の日<b>前1年以内</b>に開始した事業年度において生じた特別控除の限度超過額</li>
<li>確認テスト問2：少額減価償却資産を書いた → 特別償却準備金</li>
</ul></div>
"""),

("3つの繰越：「超過額」と「不足額」、過去を見るか未来を見るか", "措法42の6・52の2・52の3　13-2／特別償却・特別償却準備金（12/23 添削）", r"""
<p>税額控除・特別償却・特別償却準備金は、どれも「使い切れなかった分を1年だけ繰り越す」規定です。用語と期間の書き方が違うので、混ぜると失点します。</p>
<div class="grid">
<div class="box r"><h4>税額控除（13-2）</h4><div class="k">超過額</div>繰越税額控除限度<b>超過額</b><ul><li>当期から<b>過去</b>を見る</li><li>「その事業年度開始の日<b>前1年以内に開始した</b>事業年度において生じた特別控除の限度超過額」を<b>有する</b>場合</li></ul></div>
<div class="box"><h4>特別償却</h4><div class="k">不足額</div>特別償却<b>不足額</b><ul><li>生じた年度から<b>未来</b>を見る</li><li>その事業年度終了の日の翌日以後1年以内の事業年度の償却限度額に加算</li></ul></div>
<div class="box"><h4>特別償却準備金</h4><div class="k">不足額</div>積立<b>不足額</b><ul><li>生じた年度から<b>未来</b>を見る</li><li>翌期以後1年以内の事業年度に、損金経理で積み立てれば損金</li></ul></div>
</div>
<div class="lab">特別償却不足額は「普通＋特別」と比べ、特別償却の部分だけ繰り越す</div>
<div class="sbar"><div class="c3" style="flex:5"><b>普通償却限度額</b>不足しても繰り越せない</div><div class="c1" style="flex:3"><b>特別償却限度額</b>取得価額×30%</div></div>
<div class="sbar"><div class="c3" style="flex:6.5"><b>損金経理した償却費</b></div><div class="cr" style="flex:1.5"><b>不足額</b>繰越</div></div>
<div class="lab">手続規定は2つの形</div>
<div class="tw"><table>
<tr><th>規定</th><th>書き方</th></tr>
<tr><td>特別償却・準備金</td><td>確定申告書等に損金算入に関する申告の<b>記載をし、かつ</b>、償却限度額等の計算に関する<b>明細書を添付</b>した場合に限り</td></tr>
<tr class="hl"><td>税額控除（13-2）</td><td><b>(1)の規定は</b>、確定申告書等（控除を受ける金額を増加させる修正申告書<b>又は</b>更正請求書を<b>含む</b>。）に取得価額、控除を受ける金額及びその金額の計算に関する<b>明細を記載した書類の添付</b>がある場合に限り、適用する。<b>この場合において</b>、…取得価額を<b>限度とする</b></td></tr>
</table></div>
<div class="lab">主語も違う</div>
<div class="flow"><div><b>特別償却・準備金</b>中小企業者等（適用除外事業者を除く）</div><div class="r"><b>税額控除</b><b>特定</b>中小企業者等（適用除外事業者を除く）</div></div>
<div class="miss"><h4>間違えたところ（12/23）</h4><ul>
<li>13-2(2)：「繰越控除限度<b>不足額</b>」→「繰越税額控除限度<b>超過額</b>」</li>
<li>13-2(2)：「終了の日の翌日以後1年内に終了する事業年度において」（未来向き）→「開始の日<b>前1年以内に開始した</b>事業年度において生じた」（過去向き）。「その事業年度の法人税額から」も抜け</li>
<li>13-2(2)②：法人税額（①の金額を除く）×20% → 法人税額×20%（<b>(1)の控除額</b>を控除した<b>残額</b>）</li>
<li>13-2(3)：特別償却の「記載し、明細書を添付」の形で書いた。後段「この場合において…限度とする」も抜け</li>
<li>特別償却(2)：比べる相手は特別償却限度額ではなく償却限度額（普通＋特別）</li>
</ul></div>
"""),

("償却方法の早見表：取得時期で選べる方法が変わる", "法令48・48の2・51・52・53　理論5-7（12/26 添削）", r"""
<p>償却方法は「資産の種類」と「取得した時期」で決まります。<b>選べる方法が2つ以上ある資産</b>だけが、選定・届出・法定償却方法の話になります。</p>
<div class="lab">〔3〕資産ごとの償却方法（太字＝届出がないときの法定償却方法）</div>
<div class="tw"><table style="min-width:600px">
<tr><th>取得時期</th><th>建物</th><th>附属設備・構築物</th><th>その他の有形</th><th>鉱業用</th></tr>
<tr><td>〜H10.3.31</td><td>旧定額・<b>旧定率</b></td><td>旧定額・<b>旧定率</b></td><td>旧定額・<b>旧定率</b></td><td rowspan="3">鉱業権：旧定額・<b>旧生産高比例</b><br>それ以外：旧定額・旧定率・<b>旧生産高比例</b><br><small>（H19.4.1以後は「旧」が取れる）</small></td></tr>
<tr><td>H10.4.1〜H19.3.31</td><td class="x">旧定額のみ</td><td>旧定額・<b>旧定率</b></td><td>旧定額・<b>旧定率</b></td></tr>
<tr><td>H19.4.1〜H28.3.31</td><td class="x">定額のみ</td><td>定額・<b>定率</b></td><td>定額・<b>定率</b></td></tr>
<tr class="hl"><td>H28.4.1〜</td><td class="x">定額のみ</td><td class="x">定額のみ</td><td>定額・<b>定率</b></td><td>鉱業権・建物・附属設備・構築物：定額・<b>生産高比例</b><br>それ以外：定額・定率・<b>生産高比例</b></td></tr>
</table></div>
<div class="grid">
<div class="box s"><h4>無形（鉱業権を除く）・生物</h4>定額法のみ（H19.3.31以前は旧定額法）</div>
<div class="box s"><h4>リース資産</h4><ul><li>H20.3.31以前契約の国外リース資産：旧国外リース期間定額法</li><li>H20.4.1以後契約の所有権移転外リース資産：リース期間定額法</li></ul></div>
<div class="box g"><h4>(4) 特例</h4>納税地の所轄税務署長の<b>承認</b>を受けた場合には、(1)〜(3)に代えて特別な償却方法を選定することが<b>できる</b></div>
</div>
<div class="lab">〔6〕法定償却方法：「選定しなかった場合」だけ</div>
<div class="grid">
<div class="box r"><div class="k">定率法</div><h4>有形減価償却資産</h4>H19.3.31以前の取得は旧定率法</div>
<div class="box r"><div class="k">生産高比例法</div><h4>鉱業用減価償却資産・鉱業権</h4>H19.3.31以前の取得は旧生産高比例法</div>
</div>
<p class="eq">建物（H10.4.1以後）などは定額法しかないので「選定しない」ことがない。だから法定償却方法の表には出てこない</p>
<div class="lab">〔4〕選定と届出、〔5〕変更</div>
<div class="flow">
<div><b>(1) 選定単位</b>資産の区分ごと、かつ設備の種類その他一定の区分ごとに選定<strong>しなければならない</strong>。二以上の事業所があれば事業所ごとに選定<strong>できる</strong></div>
<div class="r"><b>(2) 届出</b>設立等の日の属する事業年度の確定申告書の<strong>提出期限</strong>までに、書面で<strong>納税地の</strong>所轄税務署長へ。ただし償却方法が一つの資産はこの限りでない</div>
<div><b>(3) みなし選定</b>旧定額法等を選定済みの区分と<strong>同一の区分</strong>の新資産に届出なし → 定額法等を選定したものとみなす</div>
<div class="r"><b>〔5〕変更</b>採用しようとする事業年度開始の日の<strong>前日</strong>までに申請書 → 承認。却下・承認は<strong>書面</strong>で通知。年度終了の日までに<strong>処分がなかったとき</strong>は承認みなし</div>
</div>
<div class="lab">〔2〕償却超過額の扱い</div>
<div class="sbar"><div class="c1" style="flex:5"><b>当期に損金経理した償却費</b></div><div class="c2" style="flex:2"><b>繰越償却超過額</b>前期以前の否認分</div></div>
<p class="eq">損金経理した金額には<b>繰越</b>償却超過額を含める → 合計を当期の償却限度額と比べる。帳簿価額は償却超過額の減額がされなかったものとみなす</p>
<div class="miss"><h4>間違えたところ（12/26）</h4><ul>
<li>〔2〕(1)：「償却超過額は損金経理された金額に含まれる」→「損金経理した金額には、<b>繰越</b>償却超過額を含むものとする」</li>
<li>〔4〕(1)：事業所ごとに「届け出なければならない」→ 選定することが<b>できる</b></li>
<li>〔4〕：(1)と(2)を1文に混ぜた。期限は「確定申告書を提出するまで」→「<b>提出期限</b>まで」。ただし書と(3)みなし選定が抜け</li>
<li>〔6〕：「選定した方法で償却しなかった場合」は余計。「建物等は定額」は法定償却方法ではない</li>
<li>〔3〕：鉱業用はH28.3.31以前「鉱業権／それ以外」で分ける。H28.4.1以後の欄が空欄。(4)特例が抜け</li>
<li>〔5〕：(2)に(3)の期限を混ぜた。(3)は「通知を受けなかったとき」→「<b>処分がなかったとき</b>」</li>
</ul></div>
"""),

("貸倒引当金：個別と一括の2本立て、翌期に全額戻す", "法52　理論9-1", r"""
<div class="flow">
<div><b>〔3〕使える法人</b>中小法人等（期末に大法人による完全支配関係があるもの等を除く）、銀行・保険会社等、リース取引等に係る金銭債権を持つ法人等</div>
<div><b>〔6〕外す債権</b>完全支配関係がある他の法人に対する金銭債権</div>
<div class="r"><b>〔1〕〔2〕損金経理で繰入れ</b>限度額まで損金</div>
<div><b>〔4〕手続</b>確定申告書に記載がある場合に限り適用（宥恕あり）</div>
<div class="r"><b>〔5〕翌期</b>全額を益金算入</div>
</div>
<div class="grid">
<div class="box r"><h4>〔1〕個別評価（債務者ごと）</h4><ol>
<li>更生計画認可の決定等で弁済猶予・賦払い<span class="amt">5年を経過する日までに弁済される金額以外</span></li>
<li>債務超過が相当期間継続し好転の見通しがない等<span class="amt">取立て等の見込みがない一部の金額</span></li>
<li>更生手続開始の申立て等<span class="amt">（債権 − 実質的に債権でない部分・担保等）× 50%</span></li></ol></div>
<div class="box"><h4>〔2〕一括評価（その他の債権）</h4><ol>
<li>原則<span class="amt">帳簿価額 × 貸倒実績率</span></li>
<li>中小法人等（適用除外事業者を除く）<span class="amt">法定繰入率も使える</span></li></ol></div>
</div>
<div class="miss"><h4>間違えたところ</h4><ul>
<li>〔4〕手続規定が丸ごと抜けた → 書く前に〔1〕〜〔6〕の見出しを並べる</li>
<li>〔6〕を逆の意味で書いた → 完全支配関係がある他の法人に対する金銭債権は<b>含まない</b></li>
<li>「見込額につき」→「見込額<b>として</b>」、「繰り入れている場合には」→「繰り入れた金額については」、「債務者が」→「債務者<b>につき</b>」</li>
</ul></div>
"""),

("中間申告の日付：10/1 → 11/30", "法71〜76・通則法10　理論14-1", r"""
<p>3月決算（4/1開始・前期12か月）の場合。月で数える期間は、初日を数えて（午前0時から始まるため）、応当日の<b>前日</b>で満了する。</p>
<div class="lab">① 開始の日以後6月を経過した日</div>
<div class="cal"><span class="in">4/1<small>1日目</small></span><span class="gap">…</span><span class="in">9/30<small>満了</small></span><span class="key">10/1<small>6月経過日</small></span></div>
<div class="lab">② 6月経過日から2月以内</div>
<div class="cal"><span class="in">10/1<small>1日目</small></span><span class="gap">…</span><span class="key">11/30<small>期限</small></span><span>12/1<small>応当日 ✗</small></span></div>
<div class="tw"><table>
<tr><th>方法</th><th>義務／任意</th><th>中身</th></tr>
<tr><td>〔1〕前年度実績</td><td>しなければならない</td><td>前期の確定申告に係る法人税額 × 中間期間の月数／前期の月数。<b class="x">この金額が10万円以下なら不要</b></td></tr>
<tr><td>〔2〕仮決算</td><td class="x">できる（〔1〕の事項に代えて）</td><td>〔2〕の税額が〔1〕を<b>超える</b>ときは使えない</td></tr>
<tr><td>〔6〕電子申告</td><td>しなければならない<br><span class="x">添付書類は記録用の媒体で行うことができる</span></td><td>特定法人：開始の時の資本金の額が1億円超等</td></tr>
</table></div>
<div class="miss"><h4>間違えたところ</h4><ul>
<li>10万円判定を前期の法人税額で → 按分後の①の金額で（199,800×6/12＝99,900 → 不要）</li>
<li>仮決算・電子申告のただし書を「しなければならない」→「<b>できる</b>」</li>
<li>〔2〕(3)② の大小が逆</li>
</ul></div>
"""),

# ---------------------------------------------------------------- 計算の弱点
("租税公課：4つの行き先に振り分ける", "法38・55　確認テスト第二問1（演習タブ）", r"""
<div class="grid">
<div class="box r"><h4>加算・留保</h4><ul><li>損金計上 法人税・住民税（本税）</li><li>損金計上 納税充当金</li><li>未払事業所税否認（申告期限未到来）<b>ただし製造原価算入分は除く</b></li></ul></div>
<div class="box g"><h4>加算・社外流出</h4><ul><li>附帯税等（延滞税・延滞金・過怠税）</li><li>罰科金（業務中なら役員分も。給与にしない）</li></ul></div>
<div class="box"><h4>減算・留保</h4><ul><li>納税充当金から支出した事業税等（前期分）</li></ul></div>
<div class="box s"><h4>調整なし（損金）</h4><ul><li>中間納付の事業税（延滞金を除く）</li><li>固定資産税：賦課決定の日に全額。未払でもOK</li><li>自動車税・印紙税</li><li>社会保険料の延滞金（法55の列挙にない）</li></ul></div>
</div>
<div class="lab">損金になる時期は「確定の仕方」で決まる</div>
<div class="tw"><table>
<tr><th>方式</th><th>例</th><th>損金になる日</th></tr>
<tr><td>申告納税方式</td><td>事業税・事業所税</td><td>申告の日（申告期限未到来の未払は否認）</td></tr>
<tr><td>賦課課税方式</td><td>固定資産税・自動車税</td><td>賦課決定（納税通知書）の日</td></tr>
</table></div>
<div class="miss"><h4>間違えやすいところ</h4><ul>
<li>中間納付の法人税・住民税は、延滞税・延滞金を<b>抜いてから</b>加算・留保。抜いた分は社外流出</li>
<li>事業所税の否認は 1,000,000 − 製造原価200,000 ＝ 800,000 だけ</li>
</ul></div>
"""),

("受取配当等：持株割合で4つに分ける", "法23・措法67の6　確認テスト第二問4（演習タブ）", r"""
<div class="lab">持株割合のものさし（数値は確認テストの銘柄）</div>
<div class="sbar">
<div class="c4" style="flex:1"><b>5%以下</b>非支配目的<br>20%</div>
<div class="c3" style="flex:1.3"><b>5%超〜1/3以下</b>その他<br>50%　F社10%</div>
<div class="c2" style="flex:1.3"><b>1/3超</b>関連法人<br>100%−負債利子　E社35%</div>
<div class="c1" style="flex:1"><b>100%</b>完全子法人<br>100%　D社</div>
</div>
<div class="lab">投資信託は先に「特定株式投資信託か」で分ける</div>
<div class="flow">
<div><b>特定株式投資信託でない</b>（G証券投資信託）益金不算入の<b>対象外</b></div>
<div class="r"><b>特定株式投資信託</b>（H・ETF）外国株価指数連動型でなければ<b>非支配目的とみなす</b> → 20%。持株割合は見ない</div>
</div>
<div class="tw"><table>
<tr><th>銘柄</th><th>区分</th><th>計算</th><th>不算入額</th></tr>
<tr><td>D社 100%</td><td>完全子法人</td><td>1,800,000</td><td>1,800,000</td></tr>
<tr><td>E社 35%</td><td>関連法人</td><td>2,400,000 − 負債利子96,000</td><td>2,304,000</td></tr>
<tr><td>F社 10%</td><td>その他</td><td>（572,976＋源泉147,024）×50%</td><td>360,000</td></tr>
<tr><td>H ETF</td><td>非支配目的</td><td>（304,866＋源泉55,134）×20%</td><td>72,000</td></tr>
<tr><td>G</td><td>対象外</td><td>−</td><td>0</td></tr>
</table></div>
<div class="miss"><h4>間違えやすいところ</h4><ul>
<li>手取額で計上している → 源泉税を<b>足し戻して</b>から割合を掛ける</li>
<li>F社は名義が役員でも実質所得者課税で当社の配当</li>
</ul></div>
"""),

("寄附金：3つの箱と2つの限度額", "法37・令73・令77の2　確認テスト第二問5・6（演習タブ）", r"""
<div class="grid">
<div class="box"><h4>国等・指定寄附金</h4>全額損金<ul><li>県立高校PTA（体育館は高校に帰属）</li><li>千葉県への低額譲渡 10,000,000</li><li>日赤の災害救護（財務大臣承認）</li><li>学生支援機構のうち学資の貸与分</li></ul><div class="k">12,000,000</div></div>
<div class="box g"><h4>特定公益増進法人等</h4>特別限度額まで<ul><li>日赤の経常経費</li><li>学生支援機構の残り</li><li>自動車安全運転センター</li></ul><div class="k">3,800,000</div></div>
<div class="box r"><h4>一般の寄附金</h4>一般限度額まで<ul><li>町内会の祭り費用</li><li>神社の社殿建設</li></ul><div class="k">2,500,000</div></div>
<div class="box s"><h4>寄附金ではない</h4><ul><li>町内会の会費 → 損金</li><li>社長個人が負担すべき大学への寄附 → 役員給与</li></ul></div>
</div>
<div class="lab">限度額の数字（大きい方に小さい割る数）</div>
<div class="tw"><table>
<tr><th></th><th>資本金＋資本準備金</th><th>寄附金支出前所得</th><th>×</th></tr>
<tr><td>一般</td><td>2.5／1000</td><td>2.5／100</td><td>1／4</td></tr>
<tr><td>特増</td><td>3.75／1000</td><td>6.25／100</td><td>1／2</td></tr>
</table></div>
<div class="lab">低額譲渡：寄附金は「時価 − 対価」</div>
<div class="sbar"><div class="c1" style="flex:15"><b>対価 15,000,000</b></div><div class="cr" style="flex:10"><b>寄附金 10,000,000</b></div></div>
<p class="eq">時価 25,000,000。簿価 23,000,000 との差 2,000,000 が譲渡益。損益は会社と同じ△8,000,000 なので別表四の加減算はないが、支出寄附金には 10,000,000 を入れる（8,000,000 ではない）</p>
<div class="miss"><h4>間違えやすいところ</h4><ul>
<li>同じ相手でも使途で区分が変わる（日赤・学生支援機構）</li>
<li>資本基準は資本金等の額ではなく<b>資本金＋資本準備金</b></li>
</ul></div>
"""),

("資本の払戻し 発行会社：交付金銭を2つに割る", "令8①十八・令9①十二　演習タブ", r"""
<div class="lab">払戻割合 15,000,000 ÷ 70,000,000 ＝ 0.2142… → <b>0.215</b>（小数点以下3位未満切上げ）</div>
<div class="lab">交付した金銭 15,000,000 の中身</div>
<div class="sbar"><div class="c1" style="flex:86"><b>減資資本金額 8,600,000</b>40,000,000 × 0.215<br>→ 資本金等の額</div><div class="c2" style="flex:64"><b>みなし配当 6,400,000</b>残り<br>→ 利益積立金額</div></div>
<div class="lab">別表五(一)</div>
<div class="tw"><table>
<tr><th>表</th><th>行名</th><th>増③</th></tr>
<tr><td>Ⅰ</td><td>資本金等の額</td><td>△6,400,000</td></tr>
<tr><td>Ⅱ</td><td>利益積立金額</td><td>＋6,400,000</td></tr>
<tr><td>Ⅱ</td><td>資本準備金・その他資本剰余金</td><td>会計の数字を写すだけ</td></tr>
</table></div>
<div class="miss"><h4>間違えたところ（12/17）</h4><ul>
<li>行名を「みなし配当」と書いた → Ⅰ「資本金等の額」、Ⅱ「利益積立金額」</li>
<li>資本準備金 1,500,000 は会計の中の振替。調整行にしない</li>
</ul></div>
"""),

("資本の払戻し 株主：譲渡原価は帳簿価額×払戻割合", "法24・法61の2⑱・令119の9　演習タブ", r"""
<div class="lab">受け取った金銭 2,250,000（15,000株／100,000株）の中身</div>
<div class="sbar"><div class="c1" style="flex:129"><b>譲渡対価 1,290,000</b></div><div class="c2" style="flex:96"><b>みなし配当 960,000</b>源泉 196,032</div></div>
<div class="lab">譲渡原価は「帳簿価額 × 発行会社と同じ払戻割合」</div>
<div class="sbar"><div class="c3" style="flex:258"><b>譲渡原価 2,580,000</b>12,000,000 × 0.215</div><div class="c4" style="flex:942">残る帳簿価額 9,420,000</div></div>
<p class="eq">譲渡損益 1,290,000 − 2,580,000 ＝ △1,290,000</p>
<div class="lab">会社は手取額を全額「受取配当金」にしていた</div>
<div class="flow">
<div><b>会社の利益</b>＋2,053,968</div>
<div><b>税務の利益</b>960,000 − 196,032 − 1,290,000 ＝ △526,032</div>
<div class="r"><b>差 2,580,000</b>有価証券 減算・留保</div>
</div>
<div class="miss"><h4>間違えたところ（12/17）</h4><ul>
<li>有価証券 ＋330,000（加算）と書いた → <b>△2,580,000（減算・留保）</b></li>
<li>△330,000 になるのは、会社が受取額で有価証券を減らしていた場合。会社の経理を必ず読む</li>
</ul></div>
"""),

("自己株式：相対は2つに割る、市場は全部資本金等", "令8①二十・二十一・令9①十四　演習タブ", r"""
<div class="lab">(1) 相対取引 4,000株を 3,000,000</div>
<div class="sbar"><div class="c1" style="flex:2"><b>取得資本金額 2,000,000</b>50,000,000÷100,000株×4,000株<br>→ Ⅱ 自己株式</div><div class="c2" style="flex:1"><b>みなし配当 1,000,000</b>→ Ⅰ 自己株式</div></div>
<div class="lab">(2) 市場で 1,000株を 900,000</div>
<div class="sbar"><div class="c1" style="flex:1"><b>全額 900,000 が資本金等の額の減少</b>みなし配当なし（法24①五号括弧書）→ Ⅱ 自己株式のみ</div></div>
<div class="lab">(3) 欠損填補（その他資本剰余金 8,000,000 → 繰越利益剰余金）</div>
<div class="sbar"><div class="c4" style="flex:1"><b>税務仕訳なし</b>資本金等も利益積立金も動かない。Ⅰ・Ⅱに会計の数字を写して正味ゼロ</div></div>
<div class="tw"><table>
<tr><th></th><th>Ⅰ（利益積立金額）</th><th>Ⅱ（資本金等の額）</th></tr>
<tr><td>(1) 相対</td><td>自己株式 △1,000,000</td><td>自己株式 △2,000,000</td></tr>
<tr class="hl"><td>(2) 市場</td><td>記入なし</td><td>自己株式 △900,000</td></tr>
<tr><td>合計</td><td>△1,000,000</td><td>△2,900,000</td></tr>
</table></div>
<div class="miss"><h4>間違えたところ（12/17）</h4><ul>
<li>(2) 市場購入をⅠに △900,000 → 割り振らずに<b>全額Ⅱ</b></li>
<li>次に相対で取得するときの直前の発行済株式数は、自己株式5,000株を除いた 95,000株</li>
</ul></div>
"""),
    ('組織再編：入口は対価、次に資本関係で要件を積み上げる', '法2十二の八・十二の十一・令4の3\u3000問題5', r"""<div class="flow">
<div class="r"><b>入口：金銭等不交付</b>合併法人株式又は合併親法人株式のいずれか一方の株式以外の資産が交付されないこと（剰余金の配当・反対株主の買取請求の金銭は除く）</div>
<div><b>100%：完全支配関係</b>関係の継続見込みだけ</div>
<div><b>50%超：支配関係</b>関係継続 ＋ 従業者 ＋ 事業継続</div>
<div class="r"><b>50%以下：共同事業</b>従業者 ＋ 事業継続 ＋ 関連性 ＋ 規模又は特定役員 ＋ 株式継続保有</div>
</div>
<div class="tw"><table>
<tr><th>要件（合併）</th><th>100%</th><th>50%超</th><th>共同事業</th></tr>
<tr><td>① 金銭等不交付</td><td class="c">✓</td><td class="c">✓</td><td class="c">✓</td></tr>
<tr><td>② 資本関係の継続見込み</td><td class="c">✓</td><td class="c">✓</td><td class="c">—</td></tr>
<tr><td>③ 従業者のおおむね80%以上が合併法人の業務に従事見込み</td><td class="c">—</td><td class="c">✓</td><td class="c">✓</td></tr>
<tr><td>④ 主要な事業が合併法人で引き続き行われる見込み</td><td class="c">—</td><td class="c">✓</td><td class="c">✓</td></tr>
<tr><td>⑤ 被合併事業と合併事業が相互に関連</td><td class="c">—</td><td class="c">—</td><td class="c">✓</td></tr>
<tr><td>⑥ 規模の割合がおおむね5倍以内 <b>又は</b> 特定役員の引継ぎ</td><td class="c">—</td><td class="c">—</td><td class="c">✓</td></tr>
<tr><td>⑦ 支配株主に交付された株式の全部を継続保有見込み（支配株主がいなければ不要）</td><td class="c">—</td><td class="c">—</td><td class="c">✓</td></tr>
</table></div>
<p class="eq">分割で加わるもの：分割型分割は按分型（株主の持株数に応じて交付）／50%超・共同事業は「主要な資産・負債の移転」／分社型の株式継続保有は分割法人が全部を保有。</p>
<div class="lab">適格・非適格で何が変わるか</div>
<div class="tw"><table>
<tr><th></th><th>適格</th><th>非適格</th></tr>
<tr><td>被合併法人</td><td>帳簿価額で引継ぎ（譲渡損益なし）</td><td>時価で譲渡（譲渡損益を最後事業年度に計上）</td></tr>
<tr class="hl"><td>貸借差額</td><td>資本金等の額・利益積立金額の引継ぎで埋まる → <b>資産調整勘定は出ない</b></td><td>対価の時価 − 時価純資産 → 資産調整勘定・負債調整勘定（60月で均等）</td></tr>
<tr><td>繰越欠損金</td><td>引き継げる（支配関係5年以内は制限、みなし共同事業要件で解除）</td><td>引き継げない</td></tr>
<tr><td>株主</td><td>みなし配当なし。旧株の簿価を付け替え</td><td>みなし配当あり</td></tr>
</table></div>
<div class="lab">適格合併で引き継ぐもの（問題5 第二問）</div>
<div class="grid">
<div class="box"><h4>耐用年数</h4>被合併法人の年数（中古の見積年数も）／合併法人の見積／簡便法。K 建物は 0.034</div>
<div class="box"><h4>繰越償却超過額</h4>合併法人の過年度の償却超過額。L 機械 700,000</div>
<div class="box"><h4>簿価切捨額</h4>受入価額が直前の簿価に満たない部分は合併事業年度前の損金経理額とみなす。M 機械 600,000</div>
<div class="box"><h4>一括償却資産</h4>取得価額 × 合併の日から期末までの月数／36。限度超過額も引継ぎ</div>
<div class="box s"><h4>その他</h4>納税充当金、株式の所有期間（所得税額控除）</div>
</div>
<div class="lab">ファンドが買った会社どうしの合併</div>
<div class="tw"><table>
<tr><th>ファンドの持ち方</th><th>型</th><th>事業関連性</th></tr>
<tr><td>両社を100%／50%超</td><td>同一者による完全支配関係／支配関係（合併後も<b>ファンドとの関係が続く見込み</b>が必要。エグジット予定なら満たさない）</td><td class="c">いらない</td></tr>
<tr class="hl"><td>50%以下／継続見込みなし</td><td>共同事業</td><td class="c x">必要（無関係なら非適格）</td></tr>
</table></div>
<p class="eq">適格でも、支配関係5年以内なら繰越欠損金の引継ぎ・使用に制限。外すにはみなし共同事業要件（事業関連性を含む）。事業のない買収用SPCとの合併は適格でも制限が外れない。</p>
<div class="miss"><h4>間違えたところ（12/29 問題5）</h4><ul>
<li>第一問：適格合併と判定したのに、貸借差額 21,780,000 を資産調整勘定として 6/60 で 2,178,000 減算した → 適格なら<b>計算しない</b></li>
<li>第二問：K 建物で ×0.9 が抜け、償却率は F倉庫の 0.027 を流用。一括償却資産を 12/36 にした（合併の日から期末までの6か月 → 6/36）</li>
<li>第二問：M 機械の簿価切捨額 600,000 を償却額の側に足して加算にした → 過年度の償却超過額として限度額の側に足し、認容 77,894</li>
</ul></div>
"""),
    ('非適格分割型分割の株主：みなし配当と旧株の譲渡に分ける', '法24①二・法61の2④・令23①二\u3000問題5 第三問', r"""<div class="lab">交付を受けた財産 4,994,000（庚株式 時価 3,800,000 ＋ 金銭 1,194,000）</div>
<div class="sbar"><div class="cr" style="flex:2.2"><b>530,000</b>みなし配当</div><div class="c1" style="flex:8.4"><b>4,464,000</b>資本金等の額のうち持分対応額（180,000,000 × 0.186 × 20,000株／150,000株）＝ 旧株の譲渡対価</div></div>
<div class="grid">
<div class="box"><h4>割合</h4>(78,120,000 − 44,300,000) ÷ (462,000,000 − 280,000,000) ＝ 0.18582… → <b>0.186</b>（小数点以下3位未満切り上げ）</div>
<div class="box"><h4>旧株（己株式）</h4>譲渡原価 24,000,000 × 0.186 ＝ 4,464,000。譲渡損益 0、残る簿価 19,536,000 → 調整なし</div>
<div class="box r"><h4>新株（庚株式）は時価</h4>税務 3,800,000 − 会社 4,464,000<span class="amt">庚株式認定損 664,000（減算・留保）</span></div>
</div>
<div class="tw"><table>
<tr><th></th><th>適格</th><th>非適格・株式だけ</th><th>非適格・金銭も（本問）</th></tr>
<tr><td>みなし配当</td><td>なし</td><td>あり</td><td>あり</td></tr>
<tr><td>旧株の譲渡損益</td><td>なし</td><td>なし</td><td class="x">あり</td></tr>
<tr><td>新株の取得価額</td><td>旧株簿価×割合</td><td>旧株簿価×割合 ＋ みなし配当</td><td class="x">時価</td></tr>
</table></div>
<p class="eq">受取配当等の益金不算入額：(1,200,000 − 48,000) ＋ 530,000 × 50% ＋ 800,000 × 20% ＝ 1,577,000。みなし配当の源泉 108,226 は所有期間で按分しない。</p>
<div class="miss"><h4>間違えたところ（12/29）</h4><ul>
<li>割合を 18.5% にした → 切り上げて 0.186。みなし配当 554,000・益金不算入額 1,589,000 にずれた</li>
<li>庚株式を「加算 24,000」とした → 金銭も交付されているので新株は時価。差額 664,000 を<b>減算</b></li>
</ul></div>
"""),
]
