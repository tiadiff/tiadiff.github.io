"""LibreCodec · 한국어."""

LANGUAGE = {
    "code": "ko",
    "html": "ko",
    "og": "ko_KR",
    "name": "한국어",
    "hint": "이 페이지는 한국어로도 볼 수 있습니다.",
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
    "navigation": "현재 위치",
    "skip": "본문으로 건너뛰기",
    "guides": "사용 안내",
    "source": "소스 코드",
    "languages": "언어",
    "download": "LibreCodec 다운로드",
    "download_short": "다운로드",
    "download_note": "무료 ZIP 파일({size} MB), 64비트 Windows 11 및 10용",
    "version": "버전 {version}",
    "copy": "복사",
    "copied": "복사됨",
    "short_answer": "핵심 내용",
    "questions": "자주 묻는 질문",
    "more_guides": "관련 안내",
    "checked": "확인 날짜: {date}",
    "sources": "참고 자료",
    "footer_licence": "MIT 라이선스로 공개한 오픈 소스 프로그램입니다. 함께 제공되는 FFmpeg, dav1d, libjxl 등에는 각각의 라이선스가 적용됩니다.",
    "footer_patents": "국가에 따라 HEVC 등 일부 형식에 특허가 적용됩니다. LibreCodec에는 특허 라이선스가 포함되지 않으므로 제품에 넣기 전에 별도 허가가 필요한지 확인하세요.",
    "footer_trademark": "LibreCodec은 Microsoft, Apple 또는 각 형식의 권리자와 제휴하지 않습니다. 이름은 호환성을 설명하는 용도로만 사용합니다.",
    "footer_problem": "파일을 열 수 없는 문제 신고",
    "footer_projects": "tiadiff의 다른 프로그램"
}

INSTALL = """
<div class="note"><p>LibreCodec 설치 파일에는 디지털 서명이 없습니다. 실행하기 전에 <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">배포 출처를 확인하세요</a>. Windows에서 차단하는 경우에도 보안 설정을 끄지 마세요.</p></div>
<ol class="steps">
  <li><strong>ZIP 파일을 다운로드</strong>한 뒤 <em>모두 압축 풀기</em>를 선택합니다.</li>
  <li>압축을 푼 폴더에서 <strong><code>install.cmd</code>를 실행</strong>하고 출처를 확인한 뒤 변경을 허용합니다.</li>
  <li>새 형식을 사용할 <strong>앱을 완전히 닫았다가 다시 엽니다</strong>.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: Windows 11 및 10용 무료 HEVC, HEIC, AV1 코덱",
    "description": "Windows에서 쓰던 앱으로 iPhone의 HEIC 사진, HEVC 및 AV1 동영상, DTS 오디오를 열 수 있습니다. 무료 오픈 소스이며 자동 업데이트를 지원합니다.",
    "h1": "익숙한 Windows 앱에서 HEVC, HEIC, AV1 열기",
    "lead": "LibreCodec은 Windows에 없는 디코더를 추가합니다. 미디어 플레이어, 사진 앱, 파일 탐색기에서 iPhone 사진과 4K 동영상을 열고 소리가 나지 않던 영화도 재생할 수 있습니다. 무료로 제공되며 자동으로 업데이트됩니다.",
    "demo_label": "같은 파일의 설치 전과 설치 후 비교",
    "demo_alone": "Windows만 사용",
    "demo_with": "LibreCodec 설치 후",
    "demo": [
        [
            "IMG_4021.HEIC",
            "HEIC 사진",
            "확장 필요",
            "열기 가능"
        ],
        [
            "drone-4k.mp4",
            "HEVC 동영상",
            "코덱 없음",
            "재생 가능"
        ],
        [
            "film.mkv",
            "DTS 오디오",
            "소리 없음",
            "소리와 함께 재생"
        ],
        [
            "A001_C003.mov",
            "Apple ProRes",
            "코덱 없음",
            "재생 가능"
        ],
        [
            "poster.jxl",
            "JPEG XL",
            "확장 필요",
            "열기 가능"
        ],
        [
            "tv.ts",
            "TV 녹화 파일",
            "자막 없음",
            "자막과 함께 재생"
        ]
    ],
    "demo_note": "추가 코덱이 없는 PC의 예입니다. 제조사에 따라 일부 코덱이 기본으로 설치되어 있을 수 있습니다.",
    "proof_title": "재생 가능한 파일 수 비교",
    "proof_text": "FFmpeg 개발자가 모은 드물거나 처리하기 어려운 형식의 동영상과 오디오 파일 3,912개로 Windows 11 미디어 플레이어의 재생 엔진을 시험했습니다.",
    "proof_alone": "Windows만 사용",
    "proof_with": "LibreCodec 0.15.0 설치 후",
    "proof_note": "일상적으로 쓰는 파일이라면 Windows만으로도 이보다 훨씬 많이 재생됩니다. <a href=\"{repo}/blob/main/CHANGELOG.md\">측정 방법</a>",
    "sound_link": "소리가 들리지 않는 오디오 트랙 확인",
    "formats_title": "지원하는 주요 형식",
    "formats": [
        [
            "동영상",
            "HEVC(H.265) 및 AV1(HDR 포함), VVC, VP9, MPEG-2, VC-1, 10비트 H.264"
        ],
        [
            "카메라 및 편집",
            "ProRes, DNxHD, DNxHR, CineForm, 4:2:2 HEVC 및 H.264, MXF 파일"
        ],
        [
            "사진 및 이미지",
            "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG 등. 파일 탐색기에서 미리 보기 지원"
        ],
        [
            "오디오",
            "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS, DTS-HD, 다채널 Opus 및 AAC, Monkey’s Audio, DSD"
        ],
        [
            "자막",
            "TV 녹화물의 텔레텍스트와 DVB, Blu-ray 및 DVD 자막, WebVTT"
        ],
        [
            "이전 형식 및 미완성 파일",
            "OBS Studio에서 녹화가 중단된 파일, RealMedia, Flash 동영상 등 Windows가 인식하지 못하는 약 280종의 파일"
        ]
    ],
    "install_title": "설치 방법",
    "install_other_title": "명령 하나로 설치",
    "install_other": "PowerShell에서 이 명령을 실행하면 최신 버전을 다운로드하고 검증한 뒤 설치합니다.",
    "install_remove": "삭제하려면 <em>설정 → 앱</em>에서 <strong>HEVC, HEIC, &amp; More LibreCodec</strong>을 찾으세요.",
    "limits_title": "설치 전 확인 사항",
    "updates_title": "자동 업데이트",
    "updates": "Windows가 하루 한 번 GitHub에서 안정 버전을 확인하고 검증한 뒤 백그라운드에서 설치합니다. 데이터 통신 연결에서는 기다립니다. 자동 업데이트는 끌 수 있습니다. 0.15.0 이전 버전은 한 번 직접 덮어 설치해야 합니다.",
    "limits": [
        "<strong>Edge</strong>에서 웹의 HEVC 동영상을 재생하려면 Microsoft 확장이 필요합니다. Chrome과 Opera는 자체 디코더를 사용합니다. Firefox는 그래픽 카드가 HEVC를 지원하면 LibreCodec을 사용할 수 있습니다.",
        "LibreCodec은 Blu-ray 디스크나 스트리밍 서비스의 <strong>보호된 동영상</strong>을 지원하지 않습니다.",
        "<strong>Snapdragon PC는 지원하지 않습니다.</strong> Intel 또는 AMD 프로세서가 필요합니다.",
        "<strong>파일을 여는 프로그램입니다.</strong> 형식을 변환하지는 않습니다.",
        "<strong>한 편만 보려면</strong> 자체 코덱을 갖춘 무료 VLC도 선택지입니다."
    ],
    "faq": [
        [
            "정말 무료인가요?",
            "네. 소스 코드를 MIT 라이선스로 공개합니다. 광고, 계정 가입, 유료 버전이 없습니다."
        ],
        [
            "배포 출처를 확인할 수 있나요?",
            "GitHub가 공개 소스에서 빌드하고 배포 전에 Microsoft Defender로 검사합니다. <a href=\"{repo}#installation\">다운로드 출처 확인 방법</a>을 참고하세요. 회사의 서명이 없어 Windows가 경고를 표시할 수 있습니다."
        ],
        [
            "Microsoft Store의 HEVC 비디오 확장도 필요한가요?",
            "미디어 플레이어, 사진 앱, 파일 탐색기에는 필요하지 않습니다. Edge에서 웹의 HEVC 동영상을 보려면 필요합니다. 설치되어 있으면 Windows가 먼저 사용합니다."
        ],
        [
            "어떤 Windows 버전에서 동작하나요?",
            "64비트 Windows 11 또는 64비트 Windows 10 버전 1809 이상이 필요합니다."
        ]
    ]
}

HEVC = {
    "title": "Windows 11에서 HEVC(H.265) 동영상 재생하기",
    "description": "iPhone 동영상이 열리지 않을 때 오류 0xC00D5212와 0xC00D36C4의 차이를 확인하고 Microsoft 확장, VLC, LibreCodec을 비교해 보세요.",
    "nav": "HEVC 동영상",
    "answer": "먼저 영상이 실제로 HEVC인지 확인하세요. 한 편만 보려면 VLC를, Windows 기본 앱에서 재생하려면 Microsoft 확장이나 LibreCodec을 사용할 수 있습니다.",
    "check_link": "MP4나 MOV 영상이 HEVC인지 확인",
    "h1": "Windows 11에서 HEVC(H.265) 동영상 재생하기",
    "faq": [
        [
            "iPhone은 왜 HEVC로 촬영하나요?",
            "고효율 형식을 쓰면 저장 공간을 줄일 수 있습니다. 지원되는 촬영 모드라면 설정 → 카메라 → 포맷에서 높은 호환성을 선택할 수 있습니다."
        ],
        [
            "변환해도 되나요?",
            "H.264 등으로 변환할 수 있지만 시간이 걸리고 재압축으로 화질이 달라질 수 있습니다. 원본을 남겨 두세요."
        ],
        [
            "Windows 10에서도 쓸 수 있나요?",
            "Intel 또는 AMD 프로세서를 쓰는 64비트 Windows 10 버전 1809 이상에서 가능합니다."
        ]
    ],
    "sources": [
        [
            "Microsoft: Media Foundation 오류 정의",
            "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"
        ],
        [
            "Microsoft: Windows에서 지원하는 코덱",
            "https://learn.microsoft.com/ko-kr/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: 사진 앱에서 파일 형식을 볼 수 없는 경우",
            "https://support.microsoft.com/ko-kr/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: HEIF 및 HEVC 미디어 사용",
            "https://support.apple.com/ko-kr/116944"
        ]
    ],
    "body": """
<h2>오류 코드는 무엇을 뜻하나요?</h2>
<p><strong>0xC00D5212</strong>는 Windows가 적절한 디코더를 찾지 못했다는 뜻입니다. HEVC 문제로 단정할 수 없습니다. 화면이 나오는데 소리만 없다면 오디오 트랙부터 확인하세요.</p>
<p><strong>0xC00D36C4</strong>는 스트림 형식을 인식하지 못했다는 뜻입니다. 파일 크기를 원본과 비교하고 전송이 중간에 끊겼다면 다시 복사하세요.</p>
<h2>세 가지 방법 비교</h2>
<div class="table" role="region" aria-label="HEVC 동영상" tabindex="0"><table>
<thead><tr><th scope="col">항목</th><th scope="col">Microsoft 확장</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
  <tr><th scope="row">가격</th><td>스토어에서 확인</td><td>무료</td><td>무료</td></tr>
  <tr><th scope="row">미디어 플레이어 및 사진 앱</th><td>지원</td><td>VLC 안에서만</td><td>지원</td></tr>
  <tr><th scope="row">iPhone HEIC 사진</th><td>HEIF 확장도 필요</td><td>미지원</td><td>지원</td></tr>
  <tr><th scope="row">파일 탐색기 썸네일</th><td>지원</td><td>미지원</td><td>지원</td></tr>
  <tr><th scope="row">Edge에서 웹 HEVC 재생</th><td>지원</td><td>미지원</td><td>미지원</td></tr>
  <tr><th scope="row">DTS 및 ProRes</th><td>미지원</td><td>VLC에서 지원</td><td>지원</td></tr>
  <tr><th scope="row">회사 디지털 서명</th><td>있음</td><td>있음</td><td>아직 없음</td></tr>
</tbody>
</table></div>
<p>VLC는 자체 디코더를 사용하며 다른 앱에 코덱을 추가하지 않습니다. Microsoft Store 가격은 지역에 따라 달라질 수 있습니다.</p>
<h2>LibreCodec으로 Windows에 HEVC 추가</h2>
{install}
<p>미디어 플레이어로 동영상을 다시 열고 파일 탐색기에 썸네일이 보이는지 확인하세요.</p>
<h2>4K 영상이 끊길 때</h2>
<p>그래픽 카드가 지원하면 GPU로, 아니면 CPU로 디코딩합니다. 카메라의 4:2:2 영상은 지원하지 않는 그래픽 카드도 많습니다. Intel 내장 그래픽을 사용할 수 있는 경우도 있습니다. <a href="{repo}/blob/main/docs/troubleshooting.md">디코더 확인 방법</a>을 참고하세요.</p>
<h2>웹브라우저에서 재생</h2>
<ul>
  <li>Chrome과 Opera는 호환되는 그래픽 카드가 있으면 자체적으로 재생합니다.</li>
  <li>Firefox는 지원되는 그래픽 카드와 LibreCodec을 함께 사용할 수 있습니다.</li>
  <li>Edge에서 웹의 HEVC 영상을 보려면 Microsoft 확장이 필요합니다.</li>
</ul>
"""
}

HEIC = {
    "title": "Windows 11에서 iPhone HEIC 사진 여는 방법",
    "description": "사진 앱이 비디오 확장을 요청하는 이유와 HEIF 및 HEVC의 차이를 확인하세요. 사진을 변환하지 않고 열거나 JPEG로 전송하는 방법도 알아봅니다.",
    "nav": "HEIC 사진",
    "answer": "HEIC 사진은 보통 HEIF 컨테이너 안에 HEVC로 압축된 이미지가 들어 있습니다. 원본을 변환하지 않고 보려면 사진 앱에서 둘 다 지원해야 합니다.",
    "check_link": "사진이 HEIC인지 JPEG인지 확인",
    "h1": "Windows 11에서 iPhone HEIC 사진 여는 방법",
    "faq": [
        [
            "HEIC와 HEIF의 차이는 무엇인가요?",
            "HEIF는 여러 압축 방식을 담을 수 있는 컨테이너입니다. HEIC 사진에는 보통 HEVC가 사용됩니다."
        ],
        [
            "JPEG로 저장할 수 있나요?",
            "지원하는 이미지 편집기에서 다른 이름으로 저장하거나 내보내세요. 확장자만 바꾸면 변환되지 않습니다."
        ],
        [
            "열기만 해도 화질이 떨어지나요?",
            "아니요. 표시할 때 원본은 바뀌지 않습니다. JPEG로 내보내면 재압축되므로 원본 HEIC를 보관하세요."
        ]
    ],
    "sources": [
        [
            "Microsoft: 사진 앱에서 파일 형식을 볼 수 없는 경우",
            "https://support.microsoft.com/ko-kr/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"
        ],
        [
            "Apple: HEIF 및 HEVC 미디어 사용",
            "https://support.apple.com/ko-kr/116944"
        ]
    ],
    "body": """
<h2>사진인데 왜 비디오 확장이 필요한가요?</h2>
<p>HEIF는 파일의 구조이고 HEVC는 이미지 압축 방식입니다. Microsoft가 HEIF 이미지 확장과 HEVC 비디오 확장을 따로 제공하는 이유입니다. 이미 설치되어 있을 수도 있습니다. JPEG에는 HEVC가 필요 없습니다.</p>
<h2>LibreCodec으로 HEIC 열기</h2>
{install}
<p>사진 앱을 다시 열고 파일 탐색기에서 썸네일을 확인하세요. AVIF와 JPEG XL도 지원합니다.</p>
<h2>사진이 몇 장뿐이라면</h2>
<ul>
  <li>iPhone의 설정 → 앱 → 사진에서 Mac 또는 PC로 전송할 때 자동 옵션을 선택하면 케이블로 옮기면서 JPEG로 바뀔 수 있습니다.</li>
  <li>앞으로 JPEG로 촬영하려면 설정 → 카메라 → 포맷에서 높은 호환성을 선택하세요. 파일은 더 커집니다.</li>
  <li>온라인 변환기를 쓰면 사진이 다른 사람의 서버로 전송된다는 점을 고려하세요.</li>
</ul>
<h2>그래도 사진이 열리지 않는다면</h2>
<ul>
  <li>사진 앱을 완전히 닫고 다시 여세요.</li>
  <li>다른 사용자가 설치했다면 Windows에서 로그아웃한 뒤 다시 로그인하세요.</li>
  <li>원본과 크기를 비교해 빠진 부분이 있으면 다시 복사하세요.</li>
</ul>
<p>계속 문제가 있다면 개인 사진은 올리지 말고 기기 모델과 오류 메시지를 적어 <a href="{repo}/issues">문제를 알려 주세요</a>.</p>
"""
}

SOUND = {
    "title": "Windows 11에서 MKV 소리가 안 날 때: DTS, AC-3, E-AC-3",
    "description": "Windows 11 24H2에서 화면만 나오고 소리가 없을 때 MKV의 DTS, AC-3, E-AC-3 오디오 트랙과 사용 중인 디코더를 확인하는 방법입니다.",
    "nav": "동영상 소리 문제",
    "answer": "화면이 나온다면 선택한 오디오 트랙부터 확인하세요. Windows 11을 새로 설치했을 때와 기존 버전에서 업그레이드했을 때 AC-3 디코더 유무가 다를 수 있습니다.",
    "h1": "Windows 11에서 MKV 소리가 안 날 때: DTS, AC-3, E-AC-3",
    "faq": [
        [
            "AC3와 EAC3는 같은 형식인가요?",
            "아닙니다. AC3는 Dolby Digital이고 EAC3는 Dolby Digital Plus입니다. 한쪽이 재생되어도 다른 쪽은 안 될 수 있습니다."
        ],
        [
            "오디오만 변환해도 되나요?",
            "지원하는 도구로 영상은 복사하고 오디오만 AAC 등으로 변환할 수 있습니다. 원본을 남기고 채널 수를 확인하세요."
        ],
        [
            "TV 녹화물도 되나요?",
            "보호되지 않은 녹화물이라면 오디오 형식을 확인하고 다른 트랙이 있는지도 살펴보세요."
        ]
    ],
    "sources": [
        [
            "Microsoft: Windows에서 지원하는 코덱",
            "https://learn.microsoft.com/ko-kr/windows/apps/develop/media-authoring-processing/supported-codecs"
        ],
        [
            "Microsoft: Windows 11 24H2와 AC-3",
            "https://support.microsoft.com/ko-kr/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"
        ],
        [
            "LibreCodec: 사용 중인 디코더 확인",
            "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"
        ]
    ],
    "body": """
<h2>오디오 트랙 확인하기</h2>
<p>MediaInfo로 파일을 열고 선택한 트랙의 오디오 항목에서 형식을 찾으세요. 비디오 항목이 아닙니다. MP4와 MKV는 오디오 코덱이 아니라 컨테이너입니다.</p>
<h2>Windows 11에서 지원하는 주요 오디오 형식</h2>
<div class="table" role="region" aria-label="동영상 소리 문제" tabindex="0"><table>
<thead><tr><th scope="col">형식</th><th scope="col">대표적인 용도</th><th scope="col">Windows만 사용</th><th scope="col">LibreCodec 설치 후</th></tr></thead>
<tbody>
  <tr><th scope="row">AAC, MP3, FLAC</th><td>휴대폰, 음악</td><td>지원</td><td>지원</td></tr>
  <tr><th scope="row">Dolby Digital (AC-3)</th><td>TV 녹화, DVD</td><td>24H2부터 기본 제공 안 함</td><td>지원</td></tr>
  <tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>MKV, MP4</td><td>디코더에 따라 다름</td><td>지원</td></tr>
  <tr><th scope="row">DTS, DTS-HD</th><td>Blu-ray, MKV</td><td>미지원</td><td>지원</td></tr>
  <tr><th scope="row">Dolby TrueHD</th><td>Blu-ray</td><td>미지원</td><td>지원</td></tr>
</tbody>
</table></div>
<h2 id="ac3">같은 영화인데 한 PC에서만 소리가 나지 않는 이유</h2>
<p>Windows 11 24H2부터 새로 설치하면 AC-3 디코더가 없을 수 있습니다. 이전에 설치되어 있던 디코더는 24H2로 업그레이드해도 유지됩니다. PC 제조사가 제공하기도 합니다.</p>
<p>영어 AAC 트랙은 들리는데 한국어 AC-3 트랙은 들리지 않는다면 스피커 설정을 바꾸기 전에 한국어 트랙을 선택해 형식을 확인하세요.</p>
<h2>누락된 디코더 추가</h2>
{install}
<h2>소리가 여전히 나지 않는다면</h2>
<ul>
  <li>미디어 플레이어의 언어 및 자막 메뉴에서 다른 오디오 트랙을 선택하세요.</li>
  <li>플레이어를 완전히 닫았다가 다시 열어 새 디코더를 인식하게 하세요.</li>
  <li>보호된 Blu-ray 영상과 스트리밍 콘텐츠는 지원하지 않습니다.</li>
</ul>
<h2 id="decoder">설치 후 디코더 확인</h2>
<p>LibreCodec 설치 폴더에서 터미널을 열고 <code>.\\lcctl.exe status</code>를 실행합니다. AUDIO에서 해당 트랙을 찾습니다. 디코더 칸에 대시가 나오면 감지되지 않은 것입니다. 이름이 있어도 파일이 재생된다는 보장은 없습니다.</p>
<p><code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code>에서 경로를 실제 파일로 바꿔 확인합니다. 오디오가 디코딩된다면 플레이어를 다시 열고 선택한 트랙과 앱 볼륨을 확인하세요. 브라우저의 형식 확인 도구는 영상만 확인하며 오디오는 검사하지 않습니다.</p>
"""
}

JXL = {
    "title": "Windows 11·10에서 JXL(JPEG XL) 파일 여는 방법",
    "description": ".jxl 이미지가 열리지 않나요? JPEG XL을 표시하는 브라우저, Microsoft 무료 확장을 쓸 수 있는 조건, Windows 10에서 여는 방법을 알아보세요.",
    "nav": "JXL 이미지",
    "h1": "Windows 11·10에서 JXL(JPEG XL) 파일 여는 방법",
    "answer": "한 장만 보려면 파일을 Chrome 155나 Firefox 158 이상의 창으로 끌어다 놓으세요. 사진 앱과 파일 탐색기에서 보려면 Windows 11 24H2부터 Microsoft의 무료 확장으로 충분합니다. 이 확장은 Windows 10과 이전 버전의 Windows 11에는 설치되지 않습니다. 그럴 때는 LibreCodec으로 JPEG XL을 추가합니다.",
    "check_link": "이미지가 JPEG XL, JPEG, HEIC 중 무엇인지 확인",
    "body": """
<h2>세 가지 방법 비교</h2>
<div class="table" role="region" aria-label="JXL 이미지" tabindex="0"><table>
<thead><tr><th scope="col">항목</th><th scope="col">Chrome 또는 Firefox</th><th scope="col">Microsoft 확장</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">가격</th><td>무료</td><td>무료</td><td>무료</td></tr>
<tr><th scope="row">Windows 11 24H2 이상</th><td>지원</td><td>지원</td><td>지원</td></tr>
<tr><th scope="row">Windows 10, Windows 11 23H2 이하</th><td>지원</td><td>미지원</td><td>지원</td></tr>
<tr><th scope="row">사진 앱에서 열기</th><td>브라우저 안에서만</td><td>지원</td><td>지원</td></tr>
<tr><th scope="row">파일 탐색기 썸네일</th><td>미지원</td><td>지원</td><td>지원</td></tr>
<tr><th scope="row">HEIC, HEVC, DTS도 추가</th><td>미지원</td><td>미지원</td><td>지원</td></tr>
<tr><th scope="row">회사 디지털 서명</th><td>있음</td><td>있음</td><td>아직 없음</td></tr>
</tbody></table></div>
<p>Edge는 아직 JPEG XL을 표시하지 못합니다. 버전 159는 파일을 여는 대신 다운로드합니다.</p>

<h2>Windows 11 24H2 이상이라면 Microsoft 확장부터</h2>
<p><em>Win + R</em>을 누르고 <code>winver</code>를 입력해 버전을 확인하세요. 24H2 이상이면 <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>을 설치하고 사진 앱을 닫았다가 다시 여세요. 이미지가 보이면 더 필요한 것은 없습니다.</p>

<h2>Windows 10이나 이전 Windows 11에서는 LibreCodec 추가</h2>
{install}
<p>사진 앱에서 이미지를 열고 파일 탐색기의 썸네일도 확인하세요. 자동 테스트는 Windows 11과 Windows Server에서 실행됩니다. Windows 10에서 열리지 않는 이미지가 있으면 <a href="{repo}/issues">알려 주세요</a>.</p>

<h2>그래도 열리지 않는다면</h2>
<ul>
<li><strong>확장자를 <code>.jpg</code>로 바꾸지 마세요.</strong> 이름만 바뀌고 안의 형식은 그대로입니다.</li>
<li><strong>어떤 파일인지 확인하세요.</strong> <a href="{check}">파일 형식 확인 도구</a>는 이미지를 업로드하지 않고 브라우저에서 JPEG XL을 알아봅니다.</li>
<li><strong>Windows에서 로그아웃한 뒤 다시 로그인하세요.</strong> 설치 직후 썸네일이 보이지 않을 때 도움이 됩니다.</li>
</ul>
""",
    "faq": [
        ("JXL과 JPEG는 같은 형식인가요?", "아니요. JPEG XL은 더 새로운 형식입니다. JPEG를 손실 없이 JXL에 담을 수 있지만 JPEG만 지원하는 프로그램은 읽지 못합니다."),
        ("JXL 이미지를 JPEG로 바꿀 수 있나요?", "네. 사진 앱에서 열고 <em>다른 이름으로 저장</em>을 사용하세요. LibreCodec은 파일을 열기만 하고 저장하지는 않습니다."),
        ("Microsoft 확장이 있는데 LibreCodec도 필요한가요?", "JPEG XL만 본다면 필요 없습니다. HEIC 사진, HEVC 동영상, DTS 오디오처럼 그 확장에 없는 형식에 유용합니다."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: Chrome의 JPEG XL 지원(영어)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: 릴리스 노트(영어)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: Windows, Chrome, Firefox 소식(영어)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Windows 11·10에서 AV1 동영상 재생하기",
    "description": "AV1 동영상이 재생되지 않나요? 코덱을 확인하고 Microsoft 확장, VLC, LibreCodec을 비교해 보세요. AV1을 디코딩하는 그래픽 카드도 알아봅니다.",
    "nav": "AV1 동영상",
    "h1": "Windows 11·10에서 AV1 동영상 재생하기",
    "answer": "먼저 동영상을 열어 보세요. AV1 디코더가 이미 들어 있는 PC도 있습니다. 없다면 Microsoft Store의 무료 확장으로 추가할 수 있고, VLC는 자체 디코더로 재생합니다. LibreCodec은 스토어 없이 AV1을 추가하며 HEVC와 DTS도 지원합니다.",
    "check_link": "MP4나 MOV 영상이 AV1인지 HEVC인지 확인",
    "body": """
<h2>정말 AV1인가요?</h2>
<p>확장자만으로는 알 수 없습니다. <code>.mp4</code>, <code>.mkv</code>, <code>.webm</code> 파일에는 AV1뿐 아니라 HEVC, VP9, H.264도 들어갈 수 있습니다. MP4와 MOV는 브라우저의 <a href="{check}">파일 형식 확인 도구</a>로 확인하세요. MKV와 WebM은 <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>로 열어 비디오 항목에서 형식을 찾으세요.</p>

<h2>세 가지 방법 비교</h2>
<div class="table" role="region" aria-label="AV1 동영상" tabindex="0"><table>
<thead><tr><th scope="col">항목</th><th scope="col">Microsoft 확장</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">가격</th><td>무료</td><td>무료</td><td>무료</td></tr>
<tr><th scope="row">미디어 플레이어 및 사진 앱</th><td>지원</td><td>VLC 안에서만</td><td>지원</td></tr>
<tr><th scope="row">파일 탐색기 썸네일</th><td>지원</td><td>미지원</td><td>지원</td></tr>
<tr><th scope="row">Microsoft Store 없이 설치</th><td>불가</td><td>가능</td><td>가능</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes 등</th><td>미지원</td><td>VLC에서 지원</td><td>지원</td></tr>
<tr><th scope="row">회사 디지털 서명</th><td>있음</td><td>있음</td><td>아직 없음</td></tr>
</tbody></table></div>
<p>AV1만 필요하다면 <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>부터 설치해 보세요. 동영상 한 편만 보려면 <a href="https://www.videolan.org/vlc/">VLC</a>로 충분합니다.</p>

<h2>LibreCodec으로 Windows에 AV1 추가</h2>
{install}
<p>미디어 플레이어를 닫고 동영상을 다시 여세요.</p>

<h2 id="graphics-card">AV1을 디코딩하는 그래픽 카드</h2>
<p>다음 그래픽 카드는 CPU에 부담을 주지 않고 재생합니다.</p>
<ul>
<li><strong>Intel:</strong> 11세대 이상 Core 프로세서의 내장 그래픽과 Arc</li>
<li><strong>NVIDIA:</strong> GeForce RTX 30 시리즈 이상</li>
<li><strong>AMD:</strong> Radeon RX 6000 시리즈 이상(RX 6400, RX 6500 XT 제외)</li>
</ul>
<p>내 PC의 지원 여부는 LibreCodec으로 알아볼 수 있습니다. 설치 폴더에서 터미널을 열고 <code>.\\lcctl.exe status</code>를 실행한 다음 <strong>GPU DECODING</strong>에 <code>av1</code>이 있는지 확인하세요.</p>

<h2>동영상이 끊길 때</h2>
<p>지원하는 그래픽 카드가 없으면 CPU가 디코딩합니다. 오래된 CPU에는 4K 60fps가 무거울 수 있으니 1080p 버전을 찾아보세요. 지원하는 카드가 있다면 드라이버부터 업데이트하세요.</p>
""",
    "faq": [
        ("AV1과 AVIF는 같은 건가요?", "서로 관련된 형식입니다. AV1은 동영상 압축 방식이고 AVIF는 같은 방식을 쓰는 이미지 형식입니다. LibreCodec은 둘 다 엽니다."),
        ("웹페이지의 AV1에도 도움이 되나요?", "Firefox에서는 그렇습니다. 그래픽 카드가 AV1을 지원하면 CPU 대신 디코딩합니다. Chrome에는 자체 디코더가 있습니다."),
        ("동영상을 변환해도 되나요?", "무료 프로그램 HandBrake로 H.264로 바꿀 수 있습니다. 시간이 걸리고 화질이 조금 떨어지므로 원본을 남겨 두세요."),
    ],
    "sources": [
        ("Microsoft: Windows에서 지원하는 코덱(영어)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: 스토어에서 추가하는 코덱(영어)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: 11세대부터 지원하는 AV1 디코딩(영어)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: GeForce RTX 30의 AV1 디코딩(영어)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, AV1 디코딩 미지원(영어)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}

CHECK = {
    "title": "사진·동영상 형식 확인: HEIC, JPEG, HEVC, H.264 구별하기",
    "description": "MP4나 MOV 동영상이 AV1, HEVC, H.264 중 어떤 코덱을 쓰는지 확인하세요. JPEG XL, JPEG, HEIC, AVIF 사진도 구별합니다. 파일을 업로드하지 않고 브라우저에서 확인할 수 있습니다.",
    "nav": "파일 형식 확인",
    "h1": "HEIC일까요, JPEG일까요? HEVC일까요, H.264일까요?",
    "link": "사진이나 동영상 형식 확인",
    "lead": "사진이나 동영상을 선택하세요. 브라우저에서 이름이나 확장자 대신 파일 헤더를 읽습니다.",
    "select": "파일 선택",
    "drop": "또는 여기에 놓으세요",
    "private": "파일은 기기에 남습니다. 업로드나 설치가 필요 없습니다.",
    "noscript": "파일을 확인하려면 JavaScript를 지원하는 최신 브라우저가 필요합니다. 예시와 안내는 계속 읽을 수 있습니다.",
    "demo": "예시",
    "actual": "선택한 파일",
    "reset": "지우기",
    "examples": "예시로 확인",
    "codec": "인코딩",
    "tag": "코드",
    "photo": "이미지",
    "video": "동영상",
    "busy": "헤더를 읽는 중…",
    "unknown": "형식을 인식하지 못했습니다",
    "unreadable": "파일을 읽을 수 없습니다",
    "single": "파일 하나를 선택하세요",
    "advice": {
        "av1": "첫 번째 영상 트랙은 AV1을 사용합니다. 식별자는 숫자 0이 들어간 av01입니다. 비슷하게 생긴 avc1은 H.264를 뜻합니다.",
        "jxl": "이 이미지는 JPEG XL 형식입니다. 확장자를 .jxl에서 .jpg로 바꿔도 JPEG로 변환되지 않습니다.",
        "heic": "HEIF 컨테이너에 HEVC로 압축한 사진이 들어 있습니다. 사진 앱에서 열리지 않으면 둘 다 지원하는지 확인하세요.",
        "avif": "AVIF는 HEVC가 아니라 AV1을 사용합니다. 코덱을 설치하기 전에 최신 브라우저로 사진을 열어 보세요.",
        "heif": "헤더에서 HEIF 컨테이너는 확인했지만 이미지의 압축 방식은 알 수 없습니다.",
        "image": "이 형식에는 HEVC가 필요 없습니다. 열리지 않으면 다른 뷰어를 쓰거나 원본을 다시 복사하세요.",
        "hevc": "첫 번째 비디오 트랙이 HEVC(H.265)입니다. 화면이 나오지 않으면 Windows용 해결 방법을 비교하세요.",
        "video": "첫 번째 비디오 트랙은 HEVC가 아닙니다. 화면만 나오면 오디오를 확인하세요.",
        "container": "컨테이너는 인식했지만 비디오 코덱은 찾지 못했습니다. 오디오 전용 파일일 수 있습니다.",
        "unknown": "헤더 정보가 부족하거나 지원하지 않는 형식입니다. 반드시 파일이 손상된 것은 아닙니다.",
        "unreadable": "이 기기에 파일이 저장되어 있는지 확인한 뒤 다시 선택하세요.",
        "single": "여러 파일을 비교하려면 하나씩 선택하세요."
    },
    "faq": [
        [
            "어디까지 읽나요?",
            "이미지 식별 정보와 형식 코드를 찾기 위해 작은 부분을 합계 8 KiB까지 읽습니다. 파일을 재생하거나 변경하거나 보관하지 않습니다."
        ],
        [
            "확장자만 보면 안 되나요?",
            "iPhone 사진은 전송 중 JPEG로 바뀔 수 있습니다. MP4와 MOV는 컨테이너로, 안의 영상은 HEVC, H.264 등일 수 있습니다. 브라우저가 받은 사본을 확인합니다."
        ],
        [
            "재생 가능 여부까지 알 수 있나요?",
            "아니요. 첫 번째 비디오 트랙의 첫 형식 설명만 확인합니다. 오디오, 설치된 코덱, 파일 손상은 검사하지 않습니다. MKV와 WebM은 지원하지 않습니다."
        ]
    ]
}

WORKSHOP = {
    "index": "파일 형식별 안내",
    "version": "LibreCodec 0.16.0 이상 필요",
    "how": "내 PC에서 확인하기",
    "gallery": "LibreCodec 테스트 이미지 모음",
    "pair": [
        "설치 전: Canon과 Fujifilm 사진이 일반 아이콘으로 표시됨",
        "설치 후: 같은 폴더의 사진이 썸네일로 표시됨"
    ],
    "articles": {
        "raw": {
            "slug": "raw-photos-windows-11",
            "nav": "RAW 사진",
            "title": "Windows 11 사진 앱에서 RAW 파일 여는 방법",
            "description": "Canon, Nikon, Sony, Fujifilm의 RAW 사진을 Windows 11에서 변환하지 않고 확인하는 방법과 RAW 현상 프로그램이 필요한 경우를 알아봅니다.",
            "answer": "사진을 보기만 하려면 RAW를 변환하지 않아도 됩니다. 사진 앱은 카메라가 파일 안에 저장한 이미지를 보여 줄 수 있습니다. 센서의 데이터를 직접 현상하는 것과는 다릅니다.",
            "steps": [
                "원본 CR3, NEF, ARW, RAF, ORF 또는 RW2 파일을 PC에 복사합니다. 함께 생성된 파일도 보관합니다.",
                "사진을 마우스 오른쪽 단추로 클릭하고 연결 프로그램 → 사진을 선택합니다. 이미 열린다면 설정을 바꿀 필요가 없습니다.",
                "인식되지 않으면 LibreCodec을 설치하고 사진 앱을 닫은 뒤 같은 사진을 다시 엽니다. Microsoft RAW 이미지 확장이 지원하는 형식에는 해당 확장이 우선합니다."
            ],
            "question": "편집기에서 색상이 달라지는 이유는 무엇인가요?",
            "reply": "미리 보기에는 카메라 설정이 반영됩니다. 현상 프로그램은 다른 프로필을 적용할 수 있습니다. 노출과 화이트 밸런스는 원본 RAW에서 조절하세요.",
            "caption": "프로젝트 테스트: Canon EOS R3의 CR3 파일을 사진 앱으로 연 모습입니다.",
            "alt": "사진 앱의 Canon EOS R3.cr3 사진에 회색 로봇이 보입니다."
        },
        "proraw": {
            "slug": "iphone-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "Windows 11에서 iPhone의 Apple ProRAW 및 DNG 열기",
            "description": "iPhone으로 찍은 ProRAW 사진이 PC에서 열리지 않을 때 원본 DNG를 전송하는 방법과 최신 DNG 안의 JPEG XL이 미치는 영향을 확인하세요.",
            "answer": "Apple ProRAW는 .dng를 쓰지만 모든 DNG가 ProRAW인 것은 아닙니다. 일부 iPhone은 DNG 1.7 안에 JPEG XL을 저장합니다. 구형 DNG를 읽는 앱에서 지원하지 않을 수 있습니다.",
            "steps": [
                "iPhone이나 iCloud에서 수정하지 않은 원본을 전송하고 다운로드가 끝날 때까지 기다립니다.",
                "파일 탐색기에서 보기 → 표시 → 파일 확장명을 선택합니다. .jpg나 .heic로 표시되면 이름을 바꾸지 말고 원본을 다시 받으세요.",
                "LibreCodec 설치 후 사진 앱에서 DNG를 엽니다. 이전 DNG만 열린다면 새 파일을 ProRAW 편집기에서도 확인합니다."
            ],
            "question": "썸네일이 있으면 ProRAW인가요?",
            "reply": "아닙니다. 다른 휴대폰도 DNG를 저장합니다. iPhone 사진 앱에서 형식을 확인하세요. ProRAW 데이터 편집에는 호환되는 앱이 필요합니다.",
            "caption": "테스트 폴더에는 iPhone 12 Pro의 DNG, Nexus 5X의 DNG, 별도의 DNG 1.7 샘플이 있습니다.",
            "alt": "가운데 줄의 iPhone 풍경 사진과 Nexus 키보드 사진은 둘 다 DNG입니다."
        },
        "camera": {
            "slug": "cr3-nef-arw-thumbnails",
            "nav": "RAW 썸네일",
            "title": "Windows 11 파일 탐색기에서 CR3, NEF, ARW 썸네일 보기",
            "description": "Canon, Nikon, Sony 사진이 아이콘으로만 보이나요? JPEG를 이용해 파일 탐색기 표시 설정과 RAW 형식 지원 문제를 구별할 수 있습니다.",
            "answer": "같은 로컬 폴더에 JPEG와 RAW를 놓습니다. 두 사진 모두 썸네일이 없으면 보기 설정을, RAW만 없다면 카메라 지원 여부를 확인합니다.",
            "steps": [
                "파일 탐색기에서 보기 → 큰 아이콘을 선택합니다. 미리 보기 창과는 다른 설정입니다.",
                "폴더 옵션의 보기 탭에서 아이콘만 표시하고 미리 보기는 표시하지 않는 옵션을 끕니다. 클라우드 파일은 먼저 내려받습니다.",
                "사진 앱에서 CR3, NEF 또는 ARW를 엽니다. LibreCodec 설치 후 폴더를 다시 열어 비교합니다."
            ],
            "question": "특정 카메라에서 찍은 사진만 보이지 않는 이유는 무엇인가요?",
            "reply": "같은 확장자라도 모델에 따라 데이터가 다릅니다. 원본 두 장을 비교하고 기종과 촬영 모드를 기록하세요. 썸네일을 다시 만들기 위해 사진을 삭제하지 마세요.",
            "caption": "같은 폴더의 설치 전후 모습입니다. Canon과 Fujifilm 사진이 표시됩니다. iPhone DNG에는 이미 썸네일이 있었습니다. 이미지를 선택하면 확대됩니다."
        },
        "office": {
            "slug": "office-thumbnails",
            "nav": "Office 썸네일",
            "title": "Office 없이 Word, Excel, PowerPoint 썸네일 보기",
            "description": "Windows 11 파일 탐색기에서 Office를 설치하지 않고 DOCX, XLSX, PPTX 썸네일을 표시하고 일부 문서에 아이콘만 나오는 이유를 알아봅니다.",
            "answer": "LibreCodec은 일반 아이콘 대신 문서의 첫 부분을 보여 줄 수 있습니다. 폴더에서 파일을 구분하는 데 Word, Excel, PowerPoint가 없어도 됩니다.",
            "steps": [
                "비밀번호가 없는 로컬 DOCX, XLSX 또는 PPTX 파일을 썸네일이 보이는 사진 옆에 놓습니다.",
                "파일 탐색기에서 아주 큰 아이콘을 선택합니다. 미리 보기 창이 아니라 첫 페이지, 첫 셀 또는 첫 슬라이드를 살펴봅니다.",
                "아이콘만 보이면 같은 형식의 다른 문서와 비교합니다. 파일이 손상되었거나 암호로 보호되면 썸네일이 없을 수 있습니다."
            ],
            "question": "모든 페이지를 읽고 편집할 수 있나요?",
            "reply": "아니요. 썸네일은 파일을 고르는 용도입니다. 수식, 레이아웃, 다른 페이지는 호환되는 앱으로 열어 확인하세요.",
            "caption": "테스트 통합 문서의 A1:D4 셀을 그대로 옮긴 표입니다. 화면 캡처가 아닙니다."
        },
        "cad": {
            "slug": "cad-3d-step-stl-3mf",
            "nav": "CAD 및 3D",
            "title": "파일 탐색기에서 STEP, STL, 3MF 등 CAD 및 3D 썸네일 보기",
            "description": "Windows 11에서 부품과 조립품을 구별할 때 모델로부터 만든 이미지와 CAD 프로그램이 저장한 미리 보기의 차이를 확인하세요.",
            "answer": "STEP이나 STL은 형상에서 이미지를 만들 수 있습니다. FreeCAD의 FCStd 같은 일부 고유 형식은 문서에 저장된 이미지가 필요합니다.",
            "steps": [
                "모델과 연결된 부품을 내려받습니다. 아주 큰 아이콘 보기에서 .step이나 .stp 파일을 .stl 또는 .3mf와 비교합니다.",
                "내보낸 파일에만 썸네일이 있다면 CAD 프로그램에서 미리 보기를 저장하도록 설정했는지 확인합니다.",
                "FreeCAD에서 썸네일 저장을 켜고 테스트용 사본을 저장합니다. 폴더를 새로 고친 뒤 두 파일을 비교합니다."
            ],
            "question": "썸네일만 보고 3D 프린팅 가능 여부를 알 수 있나요?",
            "reply": "아니요. 단위, 치수, 벽 두께, 메시 상태는 CAD나 슬라이서에서 확인하세요. 저장된 이미지는 이전 버전일 수도 있습니다.",
            "caption": "테스트용 부품과 조립품에 포함된 이미지입니다. STEP 렌더링 결과가 아닙니다.",
            "alt": "레버와 케이스 등 여러 기계 부품의 썸네일이 격자로 보입니다."
        },
        "midi": {
            "slug": "midi-kar-karaoke-windows",
            "nav": "MIDI 및 노래방",
            "title": "Windows 11에서 MIDI와 KAR 노래방 파일을 가사와 함께 재생하기",
            "description": "미디어 플레이어로 MID, MIDI, RMI, KAR 파일을 열고 가사가 음악에 맞춰 나오는 곡과 반주만 나오는 곡의 차이를 알아보세요.",
            "answer": "MIDI 파일에는 녹음된 목소리가 아니라 음표와 연주 지시가 들어 있습니다. LibreCodec은 Windows 악기 소리를 사용하며 시간 정보가 있는 가사를 음악에 맞춰 표시합니다.",
            "steps": [
                ".mid, .midi, .rmi 또는 .kar 파일을 PC로 복사하고 연결 프로그램 → 미디어 플레이어를 선택합니다.",
                "시간에 맞춘 가사가 있는 KAR 파일로 시험합니다. 강조 표시된 줄과 그다음 줄을 확인합니다.",
                "다른 절로 이동하세요. 음악만 나오면 가사가 있다고 확인한 KAR 파일과 비교합니다."
            ],
            "question": "MP3에서 가사를 뽑을 수 있나요?",
            "reply": "아니요. MIDI의 텍스트 이벤트를 읽는 기능입니다. 오디오를 받아쓰거나 목소리와 악기 소리를 분리하지 않습니다.",
            "caption": "테스트 곡 Fra Martino의 현재 줄이 강조되고 다음 줄도 보입니다.",
            "alt": "미디어 플레이어에서 ‘campanaro’ 위에 ‘Fra Martino’가 노란색으로 표시됩니다."
        },
        "av2": {
            "slug": "av2-video-windows-11",
            "nav": "AV2 동영상",
            "title": "Windows 11에서 AV2 동영상을 재생하는 방법과 AV1과의 차이",
            "description": "MP4, MKV, WebM의 비디오 코덱을 확인하고 LibreCodec으로 AV2를 재생합니다. 고해상도나 10비트 영상이 끊길 때 확인할 사항을 안내합니다.",
            "answer": "AV2와 AV1은 다른 코덱입니다. .mp4 확장자는 컨테이너만 나타냅니다. LibreCodec은 CPU에서 dav2d를 사용해 AV2를 디코딩합니다.",
            "steps": [
                "MediaInfo의 비디오 항목에서 형식이 AV2인지 확인하고 해상도, 초당 프레임 수, 비트 깊이를 기록합니다.",
                "LibreCodec을 설치한 뒤 미디어 플레이어에서 로컬 사본을 엽니다. MP4, MKV, WebM 외에 IVF, OBU, .av2 파일도 있습니다.",
                "영상이 끊기면 해상도가 낮은 AV2와 비교하면서 CPU 사용량을 확인합니다. 고해상도나 10비트 영상은 프레임당 처리 시간이 더 길 수 있습니다."
            ],
            "question": "AV1 확장으로 AV2도 볼 수 있나요?",
            "reply": "아니요. AV2 디코더가 필요합니다. 화면이 부드럽고 소리만 안 나면 오디오 트랙을 따로 확인하세요.",
            "caption": "프로젝트 샘플에서 MP4는 컨테이너이고 AV2는 비디오 스트림입니다. 30프레임은 PC 성능 측정값이 아닙니다."
        }
    }
}
