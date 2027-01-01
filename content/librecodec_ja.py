"""LibreCodec · 日本語."""

LANGUAGE = {
    "code": "ja",
    "html": "ja",
    "og": "ja_JP",
    "name": "日本語",
    "hint": "このページは日本語でも読めます。",
    "slugs": {
        "home": "",
        "check": "file-format-check",
        "hevc": "hevc-windows-11",
        "heic": "heic-windows-11",
        "sound": "mkv-dts-dolby-audio",
        "jxl": "jxl-windows-11",
        "av1": "av1-windows-11",
    }
}

COMMON = {
    "navigation": "パンくずリスト",
    "skip": "本文へ移動",
    "guides": "使い方",
    "source": "ソースコード",
    "languages": "言語",
    "download": "LibreCodec をダウンロード",
    "download_short": "ダウンロード",
    "download_note": "無料の ZIP（{size} MB）。64 ビット版 Windows 11・10 用",
    "version": "バージョン {version}",
    "copy": "コピー",
    "copied": "コピーしました",
    "short_answer": "要点",
    "questions": "よくある質問",
    "more_guides": "関連ガイド",
    "checked": "確認日：{date}",
    "sources": "参考資料",
    "footer_licence": "MIT ライセンスのオープンソースソフトウェアです。FFmpeg、dav1d、libjxl などの同梱ソフトには、それぞれのライセンスが適用されます。",
    "footer_patents": "HEVC など一部の形式は、国によっては特許の対象です。LibreCodec に特許の利用許諾は含まれません。製品に組み込む場合は別途ご確認ください。",
    "footer_trademark": "LibreCodec は Microsoft、Apple、各形式の権利者とは関係ありません。名称は対応形式の説明に使っています。",
    "footer_problem": "ファイルを開けない場合の報告",
    "footer_projects": "tiadiff のほかのソフト"
}

INSTALL = """
<div class="note"><p>LibreCodec のインストーラーには電子署名がありません。実行前に<a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">配布元を確認してください</a>。Windows が実行をブロックした場合もセキュリティ機能を無効にしないでください。</p></div>
<ol class="steps">
  <li><strong>ZIP をダウンロードし</strong>、右クリックで「すべて展開」を選びます。</li>
  <li>展開したフォルダーで <strong><code>install.cmd</code> を実行</strong>し、内容を確認して変更を許可します。</li>
  <li>新しい形式を使うアプリを<strong>終了し、開き直します</strong>。</li>
</ol>
"""

HOME = {
    "title": "LibreCodec：Windows 11・10 用の無料 HEVC・HEIC・AV1 コーデック",
    "description": "Windows のフォトやメディア プレーヤーで iPhone の HEIC 写真、HEVC・AV1 動画、DTS 音声を開けます。無料でソースコードも公開しています。",
    "h1": "いつもの Windows アプリで HEVC・HEIC・AV1 を開く",
    "lead": "LibreCodec は Windows に不足しているデコーダーを追加します。フォト、メディア プレーヤー、エクスプローラーをそのまま使って、iPhone の写真や 4K 動画、音が出なかった映画を楽しめます。無料で自動更新にも対応しています。",
    "demo_label": "同じファイルを導入前と導入後で比較",
    "demo_alone": "Windows のみ",
    "demo_with": "LibreCodec 導入後",
    "demo": [
        [
            "IMG_4021.HEIC",
            "HEIC 写真",
            "拡張機能が必要",
            "表示可能"
        ],
        [
            "drone-4k.mp4",
            "HEVC 動画",
            "コーデックなし",
            "再生可能"
        ],
        [
            "film.mkv",
            "DTS 音声",
            "音が出ない",
            "音声付きで再生"
        ],
        [
            "A001_C003.mov",
            "Apple ProRes",
            "コーデックなし",
            "再生可能"
        ],
        [
            "poster.jxl",
            "JPEG XL",
            "拡張機能が必要",
            "表示可能"
        ],
        [
            "tv.ts",
            "テレビ録画",
            "字幕なし",
            "字幕付きで再生"
        ]
    ],
    "demo_note": "追加のコーデックがない PC の例です。メーカーが一部を搭載している場合もあります。",
    "proof_title": "再生できるファイルはどれくらい増える？",
    "proof_text": "FFmpeg の開発者が集めた珍しい形式や処理の難しい動画・音声 3,912 件を、Windows 11 のメディア プレーヤーの再生エンジンで試しました。",
    "proof_alone": "Windows のみ",
    "proof_with": "LibreCodec 0.15.0 導入後",
    "proof_note": "一般的なファイルなら Windows 単体でもこれより多く再生できます。<a href=\"{repo}/blob/main/CHANGELOG.md\">測定方法</a>",
    "sound_link": "動画の音が出ないときに音声トラックを調べる",
    "formats_title": "主な対応形式",
    "formats": [
        [
            "動画",
            "HEVC（H.265）、AV1（どちらも HDR 対応）、VVC、VP9、MPEG-2、VC-1、10 ビット H.264"
        ],
        [
            "撮影・編集用",
            "ProRes、DNxHD、DNxHR、CineForm、4:2:2 の HEVC と H.264、MXF"
        ],
        [
            "写真・画像",
            "HEIC、AVIF、JPEG XL、Photoshop、OpenEXR、SVG など。エクスプローラーの縮小表示にも対応"
        ],
        [
            "音声",
            "Dolby Digital (AC-3)、Dolby Digital Plus (E-AC-3)、TrueHD、DTS、DTS-HD、マルチチャンネルの Opus と AAC、Monkey’s Audio、DSD"
        ],
        [
            "字幕",
            "テレビ録画のテレテキストや DVB、Blu-ray、DVD、WebVTT"
        ],
        [
            "未完了の録画・旧形式",
            "OBS Studio で途中で止まった録画、RealMedia、Flash 動画など、Windows が認識しない約 280 種類のファイル"
        ]
    ],
    "install_title": "インストール手順",
    "install_other_title": "PowerShell を使う方法",
    "install_other": "このコマンドで最新版をダウンロードし、検証してからインストールします。",
    "install_remove": "削除するには「設定」→「アプリ」で <strong>HEVC, HEIC, &amp; More LibreCodec</strong> を探します。",
    "limits_title": "インストールする前に",
    "updates_title": "自動更新について",
    "updates": "Windows が 1 日 1 回 GitHub の安定版を確認し、検証後に自動でインストールします。従量制課金接続では待機します。自動更新はオフにできます。0.15.0 より前の版からは、一度だけ手動で上書きインストールしてください。",
    "limits": [
        "<strong>Edge</strong> でウェブ上の HEVC を再生するには Microsoft の拡張機能が必要です。Chrome と Opera は独自のデコーダーを使います。Firefox では GPU が HEVC に対応していれば LibreCodec を使えます。",
        "<strong>保護されたコンテンツ</strong>（Blu-ray や配信サービスなど）には対応しません。",
        "<strong>Snapdragon 搭載 PC は対象外です。</strong>Intel または AMD の 64 ビットプロセッサが必要です。",
        "<strong>再生・表示用です。</strong>形式は変換しません。",
        "<strong>動画を 1 本だけ見たい場合</strong>は、コーデック内蔵の無料プレーヤー VLC も選択肢です。"
    ],
    "faq": [
        [
            "料金はかかりますか？",
            "無料です。ソースコードは MIT ライセンスで公開しており、広告、登録、有料版はありません。"
        ],
        [
            "配布元は確認できますか？",
            "GitHub が公開ソースからビルドし、公開前に Microsoft Defender で検査します。<a href=\"{repo}#installation\">配布元の確認手順</a>をご覧ください。企業の署名がないため Windows が警告を出すことがあります。"
        ],
        [
            "Microsoft Store の HEVC ビデオ拡張機能も必要ですか？",
            "メディア プレーヤー、フォト、エクスプローラー用には不要です。Edge でウェブ上の HEVC を再生するには必要です。すでに入っている場合は Windows がそちらを優先します。"
        ],
        [
            "対応する Windows のバージョンは？",
            "64 ビット版の Windows 11 または Windows 10 バージョン 1809 以降です。"
        ]
    ]
}

HEVC = {
    "title": "Windows 11 で HEVC（H.265）動画を再生する方法",
    "description": "iPhone の動画が開けないとき、エラー 0xC00D5212 と 0xC00D36C4 の違いを確認し、Microsoft の拡張機能、VLC、LibreCodec を比較します。",
    "nav": "HEVC 動画の再生",
    "answer": "まず映像形式が HEVC か確認します。1 本だけなら VLC、Windows 標準のアプリで見るなら Microsoft の拡張機能か LibreCodec を選べます。",
    "check_link": "MP4 や MOV の映像が HEVC か確認",
    "h1": "Windows 11 で HEVC（H.265）動画を再生する方法",
    "faq": [
        [
            "なぜ iPhone の動画は HEVC なのですか？",
            "「高効率」で撮ると画質を保ちながら容量を抑えられます。「設定」→「カメラ」→「フォーマット」で、対応する撮影モードに「互換性優先」を選べます。"
        ],
        [
            "動画を変換してもよいですか？",
            "H.264 などに変換できますが、時間がかかり、再圧縮で画質が変わることがあります。元の動画を残してください。"
        ],
        [
            "Windows 10 でも使えますか？",
            "64 ビット版のバージョン 1809 以降で、Intel または AMD の PC が対象です。"
        ]
    ],
    "sources": [
        [
            "Microsoft：Media Foundation のエラー定義",
            "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"
        ],
        [
            "Microsoft：Windows で使用できるコーデック",
            "https://learn.microsoft.com/ja-jp/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft：フォトでファイルを表示できない場合",
            "https://support.microsoft.com/ja-jp/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple：HEIF と HEVC のメディアを扱う",
            "https://support.apple.com/ja-jp/116944"
        ]
    ],
    "body": """
<h2>エラーコードから分かること</h2>
<p><strong>0xC00D5212</strong> は適切なデコーダーが見つからないという意味で、HEVC が原因とは限りません。映像が出て音だけ聞こえないなら音声トラックを調べます。</p>
<p><strong>0xC00D36C4</strong> はストリーム形式を認識できないという意味です。転送元とサイズを比べ、途中で切れていればコピーし直してください。</p>
<h2>3 つの方法の違い</h2>
<div class="table" role="region" aria-label="HEVC 動画の再生" tabindex="0"><table>
<thead><tr><th scope="col">項目</th><th scope="col">Microsoft の拡張機能</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">料金</th><td>ストアで確認</td><td>無料</td><td>無料</td></tr>
  <tr><th scope="row">フォトとメディア プレーヤー</th><td>対応</td><td>VLC 内のみ</td><td>対応</td></tr>
  <tr><th scope="row">iPhone の HEIC 写真</th><td>HEIF 拡張機能も必要</td><td>非対応</td><td>対応</td></tr>
  <tr><th scope="row">エクスプローラーの縮小表示</th><td>対応</td><td>非対応</td><td>対応</td></tr>
  <tr><th scope="row">Edge 上の HEVC</th><td>対応</td><td>非対応</td><td>非対応</td></tr>
  <tr><th scope="row">DTS や ProRes の再生</th><td>対象外</td><td>VLC 内で対応</td><td>対応</td></tr>
  <tr><th scope="row">企業の電子署名</th><td>あり</td><td>あり</td><td>なし</td></tr>
</tbody>
</table></div>
<p>VLC は内蔵デコーダーを使い、ほかのアプリには追加しません。Microsoft Store での価格は地域などによって異なります。</p>
<h2>LibreCodec で HEVC を追加</h2>
{install}
<p>メディア プレーヤーを起動し直して動画を開き、エクスプローラーで縮小表示も確認します。</p>
<h2>4K 動画が途切れるとき</h2>
<p>対応していれば GPU、そうでなければ CPU がデコードします。カメラの 4:2:2 映像などでは GPU の対応が異なります。Intel の内蔵 GPU が使える場合もあります。<a href="{repo}/blob/main/docs/troubleshooting.md">デコーダーの確認手順</a>を参照してください。</p>
<h2>ブラウザーで再生する場合</h2>
<ul>
  <li>Chrome と Opera は対応 GPU があれば独自に再生できます。</li>
  <li>Firefox は対応 GPU と LibreCodec を利用できます。</li>
  <li>Edge のウェブ再生には Microsoft の拡張機能が必要です。</li>
</ul>
"""
}

HEIC = {
    "title": "Windows 11 で iPhone の HEIC 写真を開く方法",
    "description": "フォトで HEIC を開くとビデオ拡張機能を求められる理由と、HEIF と HEVC の違い、JPEG で転送する方法を説明します。",
    "nav": "HEIC 写真の表示",
    "answer": "HEIC は HEIF の中に HEVC で圧縮した写真を収めた形式です。写真を変換せずに見るには、フォトが両方を扱える必要があります。",
    "check_link": "写真が HEIC か JPEG か確認",
    "h1": "Windows 11 で iPhone の HEIC 写真を開く方法",
    "faq": [
        [
            "HEIF と HEIC の違いは？",
            "HEIF は複数の圧縮方式に対応するコンテナーです。HEIC の写真は通常 HEVC を使います。"
        ],
        [
            "JPEG として保存できますか？",
            "対応する画像編集アプリで「名前を付けて保存」または書き出しを使います。拡張子を変更するだけでは変換できません。"
        ],
        [
            "開くだけで画質は落ちますか？",
            "いいえ。表示しても元の写真は変わりません。JPEG に書き出す場合は再圧縮されるため、元の HEIC を残してください。"
        ]
    ],
    "sources": [
        [
            "Microsoft：フォトでファイルを表示できない場合",
            "https://support.microsoft.com/ja-jp/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple：HEIF と HEVC のメディアを扱う",
            "https://support.apple.com/ja-jp/116944"
        ]
    ],
    "body": """
<h2>写真なのにビデオ拡張機能が必要なのはなぜ？</h2>
<p>HEIF は入れ物、HEVC は中の画像の圧縮方式です。Microsoft は HEIF 画像拡張機能と HEVC ビデオ拡張機能を別々に提供しています。すでに入っている場合もあります。JPEG に HEVC は不要です。</p>
<h2>LibreCodec で HEIC を開く</h2>
{install}
<p>フォトを開き直してから写真とエクスプローラーの縮小表示を確認します。AVIF や JPEG XL にも対応します。</p>
<h2>写真が数枚だけなら</h2>
<ul>
  <li>iPhone の「設定」→「アプリ」→「写真」で PC への転送を「自動」にすると、ケーブル転送時に JPEG に変換されることがあります。</li>
  <li>次回から JPEG で撮るには「設定」→「カメラ」→「フォーマット」で「互換性優先」を選びます。サイズは大きくなります。</li>
  <li>オンライン変換では外部サーバーに写真を送る点に注意してください。</li>
</ul>
<h2>まだ表示されないとき</h2>
<ul>
  <li>フォトを完全に終了してから開き直します。</li>
  <li>別のユーザーがインストールした場合などは Windows にサインインし直します。</li>
  <li>元ファイルとサイズを比べて、不完全なコピーは取り直します。</li>
</ul>
<p>解決しない場合は、個人の写真を公開せずに、端末の機種とエラー内容を添えて<a href="{repo}/issues">問題を報告できます</a>。</p>
"""
}

SOUND = {
    "title": "Windows 11 で MKV の音が出ない：DTS・AC-3・E-AC-3",
    "description": "Windows 11 24H2 で動画の音が出ないとき、MKV の音声が DTS、AC-3、E-AC-3 のどれかを確認し、デコーダーを調べます。",
    "nav": "動画の音が出ない",
    "answer": "映像が出ているなら、まず選択中の音声トラックを確認してください。Windows 11 の新規インストールと上書き更新では AC-3 の有無が異なる場合があります。",
    "h1": "Windows 11 で MKV の音が出ない：DTS・AC-3・E-AC-3",
    "faq": [
        [
            "AC3 と EAC3 は同じですか？",
            "いいえ。AC3 は Dolby Digital、EAC3 は Dolby Digital Plus です。片方が再生できても、もう片方が再生できるとは限りません。"
        ],
        [
            "音声だけ変換できますか？",
            "対応ツールで映像をコピーし、音声を AAC などに変換できます。多チャンネル音声が変わることがあるため、元ファイルを残します。"
        ],
        [
            "テレビ録画にも使えますか？",
            "保護されていない録画なら、まず音声形式を確認してください。複数の音声があれば別のトラックも試します。"
        ]
    ],
    "sources": [
        [
            "Microsoft：Windows で使用できるコーデック",
            "https://learn.microsoft.com/ja-jp/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft：Windows 11 24H2 と AC-3",
            "https://support.microsoft.com/ja-jp/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"
        ],
        [
            "LibreCodec：使用中のデコーダーの確認",
            "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"
        ]
    ],
    "body": """
<h2>音声形式を調べる</h2>
<p>MediaInfo でファイルを開き、再生中のトラックの「オーディオ」欄で形式を確認します。「ビデオ」欄ではありません。MP4 と MKV はコンテナーです。</p>
<h2>Windows 11 での主な対応状況</h2>
<div class="table" role="region" aria-label="動画の音が出ない" tabindex="0"><table>
<thead><tr><th scope="col">音声形式</th><th scope="col">主な用途</th><th scope="col">Windows 単体</th><th scope="col">LibreCodec 導入後</th></tr></thead>
<tbody>
  <tr><th scope="row">AAC、MP3、FLAC</th><td>スマートフォン、音楽</td><td>対応</td><td>対応</td></tr>
  <tr><th scope="row">Dolby Digital (AC-3)</th><td>テレビ録画、DVD</td><td>24H2 から標準搭載なし</td><td>対応</td></tr>
  <tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV、MP4</td><td>デコーダーによる</td><td>対応</td></tr>
  <tr><th scope="row">DTS、DTS-HD</th><td>Blu-ray、MKV</td><td>非対応</td><td>対応</td></tr>
  <tr><th scope="row">Dolby TrueHD</th><td>Blu-ray</td><td>非対応</td><td>対応</td></tr>
</tbody>
</table></div>
<h2 id="ac3">同じ動画なのに PC によって音が違うのはなぜ？</h2>
<p>Windows 11 24H2 以降の新規インストールでは AC-3 デコーダーがないことがあります。以前から入っていれば 24H2 への更新後も残ります。PC メーカーが搭載している場合もあります。</p>
<p>例えば英語の AAC は聞こえて日本語の AC-3 だけ聞こえないなら、スピーカーを調整する前に日本語トラックの形式を確認しましょう。</p>
<h2>不足するデコーダーを追加</h2>
{install}
<h2>まだ音が出ないとき</h2>
<ul>
  <li>メディア プレーヤーの言語や字幕のメニューで別の音声トラックを選びます。</li>
  <li>プレーヤーを完全に終了し、起動し直します。</li>
  <li>保護された Blu-ray や配信映像は対象外です。</li>
</ul>
<h2 id="decoder">インストール後にデコーダーを確認</h2>
<p>LibreCodec のインストール先でターミナルを開き、<code>.\\lcctl.exe status</code> を実行します。AUDIO の該当行でデコーダーが「-」なら検出されていません。名前があっても再生できるとは限りません。</p>
<p><code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> のパスを自分のファイルに置き換えて試します。音声がデコードできたらアプリの音量と選択中のトラックを確認します。ブラウザーの判別ツールでは音声を調べられません。</p>
"""
}

JXL = {
    "title": "Windows 11・10 で JXL（JPEG XL）ファイルを開く方法",
    "description": ".jxl の画像が開けないときに、JPEG XL を表示できるブラウザー、Microsoft の無料拡張機能が使える条件、Windows 10 で開く方法を説明します。",
    "nav": "JXL 画像の表示",
    "h1": "Windows 11・10 で JXL（JPEG XL）ファイルを開く方法",
    "answer": "1 枚だけ見るなら、Chrome 155 または Firefox 158 以降のウィンドウにファイルをドラッグします。フォトとエクスプローラーで使う場合、Windows 11 24H2 以降なら Microsoft の無料拡張機能で足ります。この拡張機能は Windows 10 や以前の Windows 11 には入りません。その場合は LibreCodec で JPEG XL を追加します。",
    "check_link": "画像が JPEG XL、JPEG、HEIC のどれか確認",
    "body": """
<h2>3 つの方法の違い</h2>
<div class="table" role="region" aria-label="JXL 画像の表示" tabindex="0"><table>
<thead><tr><th scope="col">項目</th><th scope="col">Chrome・Firefox</th><th scope="col">Microsoft の拡張機能</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">料金</th><td>無料</td><td>無料</td><td>無料</td></tr>
<tr><th scope="row">Windows 11 24H2 以降</th><td>対応</td><td>対応</td><td>対応</td></tr>
<tr><th scope="row">Windows 10、Windows 11 23H2 以前</th><td>対応</td><td>非対応</td><td>対応</td></tr>
<tr><th scope="row">フォトで開く</th><td>ブラウザー内のみ</td><td>対応</td><td>対応</td></tr>
<tr><th scope="row">エクスプローラーの縮小表示</th><td>非対応</td><td>対応</td><td>対応</td></tr>
<tr><th scope="row">HEIC、HEVC、DTS も追加</th><td>対象外</td><td>対象外</td><td>対応</td></tr>
<tr><th scope="row">企業の電子署名</th><td>あり</td><td>あり</td><td>なし</td></tr>
</tbody></table></div>
<p>Edge はまだ JPEG XL を表示できません。バージョン 159 では、開かずにダウンロードされます。</p>

<h2>Windows 11 24H2 以降は、まず Microsoft の拡張機能</h2>
<p><em>Win + R</em> を押し、<code>winver</code> と入力してバージョンを確認します。24H2 以降なら <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a> を入れ、フォトを終了して開き直します。画像が表示されれば、ほかに必要なものはありません。</p>

<h2>Windows 10 や以前の Windows 11 では LibreCodec を追加</h2>
{install}
<p>画像をフォトで開き、エクスプローラーの縮小表示も確認します。自動テストは Windows 11 と Windows Server で行っています。Windows 10 で開けない画像があれば、<a href="{repo}/issues">お知らせください</a>。</p>

<h2>まだ開けないとき</h2>
<ul>
<li><strong>拡張子を <code>.jpg</code> に変えないでください。</strong>名前が変わるだけで、中身の形式は変わりません。</li>
<li><strong>形式を確認します。</strong><a href="{check}">ファイル形式の判別ツール</a>は、画像を送信せずにブラウザー内で JPEG XL を見分けます。</li>
<li><strong>Windows にサインインし直します。</strong>インストール直後に縮小表示が出ないときに試してください。</li>
</ul>
""",
    "faq": [
        ("JXL と JPEG は同じものですか？", "違います。JPEG XL は新しい形式です。JPEG を劣化なしで JXL に収めることはできますが、JPEG だけに対応したソフトでは読めません。"),
        ("JXL を JPEG に変換できますか？", "フォトで開き、「名前を付けて保存」を使います。LibreCodec はファイルを開くだけで、保存はしません。"),
        ("Microsoft の拡張機能があれば LibreCodec は不要ですか？", "JPEG XL だけなら不要です。HEIC 写真、HEVC 動画、DTS 音声など、その拡張機能に含まれない形式で役立ちます。"),
    ],
    "sources": [
        ("Microsoft Store：JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers：Chrome の JPEG XL 対応（英語）", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158：リリースノート（英語）", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL：Windows、Chrome、Firefox の最新情報（英語）", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Windows 11・10 で AV1 動画を再生する方法",
    "description": "AV1 動画が再生できないときに、映像形式の確認方法、Microsoft の拡張機能・VLC・LibreCodec の違い、AV1 をデコードできる GPU を説明します。",
    "nav": "AV1 動画の再生",
    "h1": "Windows 11・10 で AV1 動画を再生する方法",
    "answer": "まず動画を開いてみます。AV1 のデコーダーが最初から入っている PC もあります。なければ、Microsoft Store の無料拡張機能で追加できます。VLC は自前のデコーダーで再生します。LibreCodec はストアを使わずに AV1 を追加し、HEVC や DTS にも対応します。",
    "check_link": "MP4 や MOV の映像が AV1 か HEVC か確認",
    "body": """
<h2>本当に AV1 か確認する</h2>
<p>拡張子だけでは分かりません。<code>.mp4</code>、<code>.mkv</code>、<code>.webm</code> には AV1 のほか、HEVC、VP9、H.264 も入ります。MP4 と MOV は<a href="{check}">ファイル形式の判別ツール</a>をブラウザーで使います。MKV と WebM は <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> で開き、「ビデオ」欄で形式を確認します。</p>

<h2>3 つの方法の違い</h2>
<div class="table" role="region" aria-label="AV1 動画の再生" tabindex="0"><table>
<thead><tr><th scope="col">項目</th><th scope="col">Microsoft の拡張機能</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">料金</th><td>無料</td><td>無料</td><td>無料</td></tr>
<tr><th scope="row">フォトとメディア プレーヤー</th><td>対応</td><td>VLC 内のみ</td><td>対応</td></tr>
<tr><th scope="row">エクスプローラーの縮小表示</th><td>対応</td><td>非対応</td><td>対応</td></tr>
<tr><th scope="row">Microsoft Store なしで導入</th><td>不可</td><td>可能</td><td>可能</td></tr>
<tr><th scope="row">HEVC、DTS、ProRes など</th><td>対象外</td><td>VLC 内で対応</td><td>対応</td></tr>
<tr><th scope="row">企業の電子署名</th><td>あり</td><td>あり</td><td>なし</td></tr>
</tbody></table></div>
<p>AV1 だけが足りないなら、まず <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a> を試します。動画が 1 本だけなら <a href="https://www.videolan.org/vlc/">VLC</a> で十分です。</p>

<h2>LibreCodec で AV1 を追加</h2>
{install}
<p>メディア プレーヤーを終了し、動画を開き直します。</p>

<h2 id="graphics-card">AV1 をデコードできる GPU</h2>
<p>次の GPU なら、CPU に負担をかけずに再生できます。</p>
<ul>
<li><strong>Intel：</strong>第 11 世代以降の Core プロセッサーの内蔵 GPU と Arc</li>
<li><strong>NVIDIA：</strong>GeForce RTX 30 シリーズ以降</li>
<li><strong>AMD：</strong>Radeon RX 6000 シリーズ以降（RX 6400 と RX 6500 XT を除く）</li>
</ul>
<p>使っている PC の対応状況は LibreCodec で調べられます。インストール先でターミナルを開き、<code>.\\lcctl.exe status</code> を実行して、<strong>GPU DECODING</strong> に <code>av1</code> があるか確認します。</p>

<h2>動画が途切れるとき</h2>
<p>対応する GPU がなければ CPU がデコードします。古い CPU では 4K・60 fps が重すぎることがあるので、1080p 版を探してください。対応 GPU があるなら、先にドライバーを更新します。</p>
""",
    "faq": [
        ("AV1 と AVIF は同じものですか？", "関連する形式です。AV1 は動画の圧縮方式、AVIF は同じ方式を使う画像形式です。LibreCodec はどちらも開けます。"),
        ("ウェブページの AV1 にも役立ちますか？", "Firefox では役立ちます。GPU が AV1 に対応していれば、CPU の代わりに GPU がデコードします。Chrome には独自のデコーダーがあります。"),
        ("動画を変換してもよいですか？", "無料の HandBrake で H.264 に変換できます。時間がかかり、画質も少し下がるので、元の動画を残してください。"),
    ],
    "sources": [
        ("Microsoft：Windows で使用できるコーデック（英語）", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft：ストアで追加できるコーデック（英語）", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel：第 11 世代以降の AV1 デコード（英語）", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA：GeForce RTX 30 の AV1 デコード（英語）", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD：Radeon RX 6500 XT（AV1 デコード非対応、英語）", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}

CHECK = {
    "title": "写真と動画の形式を確認：HEIC・JPEG、HEVC・H.264 を判別",
    "description": "MP4 や MOV の映像が AV1、HEVC、H.264 のどれかをブラウザー内で判別します。JPEG XL、JPEG、HEIC、AVIF の画像にも対応。ファイルをアップロードする必要はありません。",
    "nav": "ファイル形式の確認",
    "h1": "HEIC か JPEG か？ HEVC か H.264 か？",
    "link": "写真や動画の形式を確認",
    "lead": "写真や動画を選んでください。ファイル名や拡張子で推測せず、ブラウザーがヘッダーを読み取ります。",
    "select": "ファイルを選択",
    "drop": "またはここにドロップ",
    "private": "ファイルは端末内に残ります。アップロードもインストールも不要です。",
    "noscript": "ファイルの確認には JavaScript が使える新しいブラウザーが必要です。例とガイドはそのまま読めます。",
    "demo": "例",
    "actual": "選択したファイル",
    "reset": "クリア",
    "examples": "例を試す",
    "codec": "圧縮方式",
    "tag": "識別コード",
    "photo": "画像",
    "video": "動画",
    "busy": "ヘッダーを読み取り中…",
    "unknown": "形式を判別できません",
    "unreadable": "ファイルを読み取れません",
    "single": "ファイルを 1 つ選んでください",
    "advice": {
        "av1": "最初の映像トラックは AV1 です。識別子は av01（数字のゼロ）です。よく似た avc1 は H.264 を示します。",
        "jxl": "この画像の形式は JPEG XL です。拡張子を .jxl から .jpg に変えるだけでは JPEG に変換されません。",
        "heic": "HEIF コンテナーの中に HEVC で圧縮した写真があります。フォトで開けないときは両方に対応しているか確認してください。",
        "avif": "AVIF は HEVC ではなく AV1 を使います。コーデックの追加前に最新のブラウザーで試してください。",
        "heif": "HEIF コンテナーは確認できましたが、画像の圧縮方式は判別できません。",
        "image": "この形式に HEVC は不要です。開けなければ別のアプリを試すか、元の画像をコピーし直してください。",
        "hevc": "最初の映像トラックは HEVC（H.265）です。映像が出ないときは Windows 向けの方法を比較してください。",
        "video": "最初の映像トラックは HEVC 以外です。映像だけが出る場合は音声を確認してください。",
        "container": "コンテナーは判別できましたが映像コーデックは不明です。音声だけのファイルかもしれません。",
        "unknown": "ヘッダーの情報が不十分か、対象外の形式です。破損とは限りません。",
        "unreadable": "この端末にダウンロード済みか確認し、もう一度選択してください。",
        "single": "複数のファイルは 1 つずつ選んでください。"
    },
    "faq": [
        [
            "どこまで読み取りますか？",
            "画像の識別情報や形式コードを探すため、合計で最大 8 KiB を小分けに読みます。再生、変更、保存はしません。"
        ],
        [
            "拡張子だけでは分かりませんか？",
            "iPhone の写真は転送時に JPEG になることがあります。MP4 や MOV は入れ物で、映像は HEVC、H.264 などです。ここでは手元のコピーを調べます。"
        ],
        [
            "再生できるかどうかも分かりますか？",
            "いいえ。動画では最初の映像トラックの先頭の形式記述だけを調べます。音声、インストール済みのコーデック、破損は調べません。MKV と WebM は対象外です。"
        ]
    ]
}

WORKSHOP = {
    "index": "ファイルの種類別ガイド",
    "version": "LibreCodec 0.16.0 以降が必要です",
    "how": "自分の PC で試す",
    "gallery": "LibreCodec のテスト画像集",
    "pair": [
        "導入前：キヤノンと富士フイルムの写真は汎用アイコン",
        "導入後：同じフォルダーで写真を縮小表示"
    ],
    "articles": {
        "raw": {
            "slug": "raw-photos-windows-11",
            "nav": "RAW 写真",
            "title": "Windows 11 のフォトで RAW 写真を開く方法",
            "description": "キヤノン、ニコン、ソニー、富士フイルムの RAW ファイルを変換せずに確認する方法と、現像ソフトが必要になる場合を紹介します。",
            "answer": "RAW 写真は変換しなくても見られます。フォトでカメラが記録したプレビューを表示するのと、センサーのデータから現像するのとは別の処理です。",
            "steps": [
                "CR3、NEF、ARW、RAF、ORF、RW2 などの元ファイルを PC にコピーします。関連ファイルも残してください。",
                "写真を右クリックし「プログラムから開く」→「フォト」を選びます。すでに開ける場合は設定を変える必要はありません。",
                "開けない場合は LibreCodec をインストールし、フォトを終了して同じ写真を開き直します。Microsoft の RAW 画像拡張機能が対応している形式ではそちらが優先されます。"
            ],
            "question": "現像ソフトと色が違うのはなぜ？",
            "reply": "プレビューにはカメラの設定が反映されます。現像ソフトは別のプロファイルを使うことがあります。露出やホワイトバランスは元の RAW で調整してください。",
            "caption": "テスト例：キヤノン EOS R3 の CR3 ファイルをフォトで表示。",
            "alt": "フォトで開いた Canon EOS R3.cr3 に灰色のロボットが写っています。"
        },
        "proraw": {
            "slug": "iphone-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "iPhone の Apple ProRAW・DNG 写真を Windows 11 で開く",
            "description": "iPhone で撮った ProRAW が PC で開けない場合に、DNG のオリジナルを転送して確認する手順と、JPEG XL の影響を説明します。",
            "answer": "Apple ProRAW の拡張子は .dng ですが、すべての DNG が ProRAW ではありません。一部の iPhone は DNG 1.7 内に JPEG XL を格納するため、古い読み取りソフトでは開けないことがあります。",
            "steps": [
                "iPhone または iCloud から未編集のオリジナルを転送し、ダウンロードの完了を待ちます。",
                "エクスプローラーの「表示」→「表示」→「ファイル名拡張子」を有効にします。.jpg や .heic なら名前を変えず、元のファイルを取り直します。",
                "LibreCodec の導入後、フォトで DNG を開きます。以前の DNG だけ開ける場合は新しい写真を ProRAW 対応の編集アプリでも試します。"
            ],
            "question": "縮小表示があれば ProRAW ですか？",
            "reply": "いいえ。ほかのスマートフォンでも DNG を作成できます。iPhone の写真アプリで形式を確認してください。編集には ProRAW 対応ソフトを使います。",
            "caption": "テストフォルダーには iPhone 12 Pro と Nexus 5X の DNG、別の DNG 1.7 サンプルがあります。",
            "alt": "中央の行の風景写真は iPhone、キーボードの写真は Nexus の DNG です。"
        },
        "camera": {
            "slug": "cr3-nef-arw-thumbnails",
            "nav": "RAW の縮小表示",
            "title": "Windows 11 で CR3・NEF・ARW のサムネイルを表示する",
            "description": "エクスプローラーでキヤノン、ニコン、ソニーの写真がアイコンになるとき、JPEG を使って表示設定と RAW 対応の問題を切り分けます。",
            "answer": "PC 内の同じフォルダーに JPEG と RAW を置きます。両方ともアイコンなら表示設定、RAW だけなら機種への対応を確認します。",
            "steps": [
                "エクスプローラーで「表示」→「大アイコン」を選択します。プレビューウィンドウとは別の設定です。",
                "フォルダーオプションの「表示」で、常にアイコンを表示し縮小版を表示しない設定をオフにします。クラウドの写真はダウンロードします。",
                "CR3、NEF、ARW をフォトで試し、LibreCodec の導入後にフォルダーを開き直して比べます。"
            ],
            "question": "特定の機種だけ縮小表示が出ないのはなぜ？",
            "reply": "同じ拡張子でも機種により中身は異なります。元の写真を 2 枚比べ、機種と撮影モードを記録してください。再表示のために写真を削除する必要はありません。",
            "caption": "同じフォルダーの導入前後。キヤノンと富士フイルムの写真が表示されました。iPhone の DNG は導入前から表示されています。画像を選ぶと拡大できます。"
        },
        "office": {
            "slug": "office-thumbnails",
            "nav": "Office の縮小表示",
            "title": "Office なしで Word・Excel・PowerPoint のサムネイルを表示",
            "description": "Windows 11 のエクスプローラーで DOCX・XLSX・PPTX の縮小版を表示し、一部だけアイコンになる原因を確認します。",
            "answer": "LibreCodec は汎用アイコンの代わりに文書の冒頭を表示できます。フォルダー内でファイルを見分けるだけなら Office は不要です。",
            "steps": [
                "PC 内のパスワードのない DOCX、XLSX、PPTX を、縮小表示が出ている写真の隣に置きます。",
                "エクスプローラーで特大アイコンに切り替え、最初のページ、セル、スライドを探します。プレビューウィンドウは使いません。",
                "アイコンのままなら同じ形式の別の文書を試します。破損したファイルやパスワード付きの文書では表示されないことがあります。"
            ],
            "question": "すべてのページを読んだり編集したりできますか？",
            "reply": "いいえ。縮小版はファイル選択用です。数式やレイアウト、次のページは対応アプリで確認します。",
            "caption": "テスト用ブックのセル A1:D4 をそのまま表にした例です。画面のキャプチャではありません。"
        },
        "cad": {
            "slug": "cad-3d-step-stl-3mf",
            "nav": "CAD と 3D",
            "title": "STEP・STL・3MF のサムネイルをエクスプローラーに表示する",
            "description": "Windows 11 で部品やアセンブリを見分けるとき、モデルから生成する画像と CAD ファイルに保存したプレビューの違いを確認します。",
            "answer": "STEP や STL では形状から画像を生成できます。FreeCAD の FCStd など一部の専用形式では文書に埋め込んだ画像が必要です。",
            "steps": [
                "モデルと参照先の部品をダウンロードし、特大アイコンで .step または .stp と .stl や .3mf を比べます。",
                "書き出したファイルだけに画像が出る場合は、CAD 側でプレビューを保存する設定を確認します。",
                "FreeCAD で縮小画像の保存を有効にし、テスト用のコピーを保存します。フォルダーを更新して両者を比較します。"
            ],
            "question": "これで 3D プリントの可否が分かりますか？",
            "reply": "いいえ。単位、寸法、壁厚、メッシュの状態は CAD やスライサーで確認します。埋め込み画像が古い場合もあります。",
            "caption": "テスト用部品とアセンブリに埋め込まれた画像です。STEP から生成したものではありません。",
            "alt": "レバーやケースなど機械部品の縮小画像が並んでいます。"
        },
        "midi": {
            "slug": "midi-kar-karaoke-windows",
            "nav": "MIDI とカラオケ",
            "title": "Windows 11 で MIDI・KAR の曲を歌詞付きで再生する",
            "description": "メディア プレーヤーで MID・MIDI・RMI・KAR を開き、歌詞が音楽に合わせて出る曲と、音だけの曲の違いを確認します。",
            "answer": "MIDI は録音した歌声ではなく音符や演奏指示を記録します。LibreCodec は Windows の楽器音を使い、曲に時刻付きの歌詞があれば同期して表示します。",
            "steps": [
                ".mid、.midi、.rmi または .kar を PC にコピーし「プログラムから開く」→「メディア プレーヤー」を選びます。",
                "歌詞の入った KAR ファイルで、強調表示された行と次の行を確認します。",
                "別の節まで移動します。音しか出ない場合は歌詞入りと分かっている KAR と比べてください。"
            ],
            "question": "MP3 から歌詞を取り出せますか？",
            "reply": "いいえ。MIDI 内のテキストイベントを読み取ります。音声の文字起こしやボーカルの分離は行いません。",
            "caption": "テスト曲「Fra Martino」では現在の行が強調され、次の行も見えます。",
            "alt": "メディア プレーヤーで「campanaro」の上の「Fra Martino」が黄色く表示されています。"
        },
        "av2": {
            "slug": "av2-video-windows-11",
            "nav": "AV2 動画",
            "title": "Windows 11 で AV2 動画を再生する方法と AV1 との違い",
            "description": "MP4、MKV、WebM の映像コーデックを確認し、LibreCodec で AV2 を再生します。10 ビット動画が途切れる場合の確認方法も紹介します。",
            "answer": "AV2 と AV1 は別のコーデックです。.mp4 は入れ物を示すだけです。LibreCodec は dav2d を使い、CPU で AV2 をデコードします。",
            "steps": [
                "MediaInfo で「ビデオ」欄が AV2 か確認し、解像度、フレームレート、ビット深度を記録します。",
                "LibreCodec の導入後、PC 内のコピーをメディア プレーヤーで開きます。MP4、MKV、WebM のほか、IVF、OBU、.av2 もあります。",
                "映像が途切れる場合は低解像度の AV2 と比較し、CPU 使用率を確認します。高解像度や 10 ビットでは処理に時間がかかる場合があります。"
            ],
            "question": "AV1 拡張機能で AV2 も見られますか？",
            "reply": "いいえ。AV2 用デコーダーが必要です。映像だけが滑らかで音が出ない場合は音声トラックを別に確認します。",
            "caption": "テストファイルの入れ物は MP4、映像は AV2 です。30 フレームは PC の性能測定値ではありません。"
        }
    }
}
