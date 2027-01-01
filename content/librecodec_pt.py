"""LibreCodec pages in Brazilian Portuguese."""

LANGUAGE = {
    "code": "pt",
    "html": "pt-BR",
    "og": "pt_BR",
    "name": "Português",
    "hint": "Esta página também está em português.",
    "slugs": {
        "home": "",
        "check": "identificar-formato",
        "hevc": "hevc-windows-11",
        "heic": "abrir-heic-windows-11",
        "sound": "video-sem-som-dts-dolby",
        "jxl": "abrir-jxl-windows-11",
        "av1": "av1-windows-11",
    },
}

COMMON = {
    "navigation": "Caminho de navegação",
    "skip": "Ir para o conteúdo",
    "guides": "Guias",
    "source": "Código-fonte",
    "languages": "Idioma",
    "download": "Baixar o LibreCodec",
    "download_short": "Baixar",
    "download_note": "ZIP gratuito, {size} MB, para Windows 11 e 10 de 64 bits",
    "version": "Versão {version}",
    "copy": "Copiar",
    "copied": "Copiado",
    "short_answer": "Resumindo",
    "questions": "Perguntas",
    "more_guides": "Mais guias",
    "checked": "Verificado em {date}",
    "sources": "Fontes",
    "footer_licence": "Código aberto sob a licença MIT. Contém FFmpeg, dav1d, libjxl e outros programas, cada um com a sua licença.",
    "footer_patents": "Alguns formatos, principalmente o HEVC, são cobertos por patentes em certos países. O LibreCodec não inclui licença de patentes: verifique se você precisa de uma antes de usá-lo em um produto.",
    "footer_trademark": "O LibreCodec não tem relação com a Microsoft, a Apple ou os donos dos formatos. Os nomes deles só dizem com o que ele funciona.",
    "footer_problem": "Avisar sobre um arquivo que não abre",
    "footer_projects": "Outros programas de tiadiff",
}

INSTALL = """
<div class="note"><p>O LibreCodec não tem assinatura digital. <a href="https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/README.md#installation">Confira a origem do pacote</a> antes de executar o instalador. Se o Windows o bloquear, mantenha as proteções ativadas.</p></div>
<ol class="steps">
  <li><strong>Baixe o ZIP</strong> e escolha <em>Extrair tudo</em>.</li>
  <li><strong>Abra o <code>install.cmd</code></strong> na nova pasta e permita as alterações.</li>
  <li><strong>Feche e abra de novo os aplicativos</strong> que devem usar os novos formatos.</li>
</ol>
"""

HOME = {
    "title": "LibreCodec: codecs HEVC, HEIC e AV1 grátis para Windows 11 e 10",
    "description": "Abra vídeos HEVC, fotos HEIC, AV1, DTS e centenas de outros formatos nos aplicativos do Windows que você já usa. Grátis, de código aberto, e se atualiza sozinho.",
    "h1": "HEVC, HEIC e AV1 nos aplicativos do Windows que você já usa",
    "lead": "O LibreCodec adiciona os decodificadores que faltam no Windows. Assim, o Reprodutor Multimídia, o Fotos e o Explorador de Arquivos abrem as fotos do iPhone, os vídeos em 4K e os filmes que ficavam mudos. É grátis e de código aberto, e se mantém atualizado sozinho.",
    "demo_label": "Os mesmos arquivos, antes e depois",
    "demo_alone": "Só o Windows",
    "demo_with": "Com o LibreCodec",
    "demo": [
        ("IMG_4021.HEIC", "Foto HEIC", "Falta uma extensão", "Abre"),
        ("drone-4k.mp4", "Vídeo HEVC", "Falta o codec", "Reproduz"),
        ("film.mkv", "Som DTS", "Sem som", "Com som"),
        ("A001_C003.mov", "Apple ProRes", "Falta o codec", "Reproduz"),
        ("poster.jxl", "JPEG XL", "Falta uma extensão", "Abre"),
        ("tv.ts", "Gravação de TV", "Sem legendas", "Com legendas"),
    ],
    "demo_note": "Em um PC sem codecs extras. Alguns fabricantes incluem parte deles.",
    "proof_title": "Quantos arquivos a mais",
    "proof_text": "Os desenvolvedores do FFmpeg guardam uma coleção de arquivos difíceis e raros. O motor do Reprodutor Multimídia do Windows 11 foi testado com 3.912 deles, entre vídeos e sons.",
    "proof_alone": "Só o Windows",
    "proof_with": "Com o LibreCodec 0.15.0",
    "proof_note": "Com os arquivos de um computador comum, o Windows sozinho se sai muito melhor. <a href=\"{repo}/blob/main/CHANGELOG.md\">Como foi medido</a> (em inglês).",
    "sound_link": "Confira a faixa de áudio se o vídeo estiver sem som",
    "formats_title": "O que ele abre",
    "formats": [
        ("Vídeo", "HEVC (H.265) e AV1, também em HDR, VVC, VP9, MPEG-2, VC-1, H.264 de 10 bits"),
        ("De câmeras e edição", "ProRes, DNxHD e DNxHR, CineForm, HEVC e H.264 em 4:2:2, arquivos MXF"),
        ("Fotos e imagens", "HEIC, AVIF, JPEG XL, Photoshop, OpenEXR, SVG e outras, com miniaturas no Explorador de Arquivos"),
        ("Som", "Dolby Digital (AC-3), Dolby Digital Plus (E-AC-3), TrueHD, DTS e DTS-HD, Opus e AAC multicanal, Monkey's Audio, DSD"),
        ("Legendas", "Teletexto e DVB de gravações de TV, Blu-ray e DVD, WebVTT"),
        ("Arquivos interrompidos e antigos", "Gravações interrompidas do OBS Studio, RealMedia, vídeo Flash e cerca de 280 tipos de arquivo que o Windows não conhece"),
    ],
    "install_title": "Instale",
    "install_other_title": "Ou com um único comando",
    "install_other": "No PowerShell, este comando baixa a versão mais recente, verifica e instala:",
    "install_remove": "Para remover, procure <strong>HEVC, HEIC, &amp; More LibreCodec</strong> em <em>Configurações &gt; Aplicativos</em>. Não sobra nada.",
    "limits_title": "O que saber antes de instalar",
    "limits": [
        "<strong>O Edge</strong> só reproduz HEVC em páginas da web com a extensão da Microsoft. O Chrome e o Opera têm o próprio decodificador. O Firefox usa o LibreCodec, se a sua placa de vídeo souber decodificar HEVC.",
        "<strong>Filmes protegidos</strong> de discos Blu-ray e de serviços de streaming não são reproduzidos.",
        "<strong>PCs com Snapdragon</strong> não são compatíveis. É preciso um processador Intel ou AMD.",
        "<strong>Ele abre arquivos, não converte.</strong>",
        "<strong>Para um único filme</strong> talvez você não precise dele: o VLC também é grátis e tem os próprios codecs.",
    ],
    "updates_title": "Ele se mantém atualizado sozinho",
    "updates": "Uma vez por dia, o Windows procura no GitHub uma nova versão estável, verifica e instala, sem janelas nem perguntas. Se a sua conexão tem limite de dados, ele espera, e você pode desativar isso. As versões anteriores à 0.15.0 ainda não sabem fazer isso: instale a nova por cima, uma única vez.",
    "faq": [
        ("O LibreCodec é grátis mesmo?", "Sim. O código-fonte é público, sob a licença MIT. Não há anúncios, conta nem versão paga."),
        ("É seguro?", "O GitHub compila cada versão a partir do código público, e o Microsoft Defender a verifica antes da publicação. Qualquer pessoa pode <a href=\"{repo}#installation\">conferir se um download veio de lá</a> (em inglês). Ele ainda não tem a assinatura de uma empresa, por isso o Windows mostra um aviso."),
        ("Ainda preciso das Extensões de Vídeo HEVC da Microsoft Store?", "Não para o Reprodutor Multimídia, o Fotos e o Explorador de Arquivos. Você precisa delas para vídeos HEVC em páginas da web no Edge. Se estiverem instaladas, o Windows continua usando primeiro essas extensões."),
        ("De qual versão do Windows eu preciso?", "Windows 11 de 64 bits, ou Windows 10 a partir da versão 1809."),
    ],
}

HEVC = {
    "title": "Como reproduzir vídeos HEVC (H.265) no Windows 11 de graça",
    "description": "O MP4 ou MOV não abre no Windows 11? Veja se o vídeo usa HEVC, entenda os erros 0xC00D5212 e 0xC00D36C4 e compare três opções de reprodução.",
    "nav": "Reproduzir vídeos HEVC",
    "h1": "Como reproduzir vídeos HEVC (H.265) no Windows 11",
    "answer": "MP4 e MOV são contêineres. O vídeo pode usar HEVC (H.265) ou H.264. Tente reproduzi-lo primeiro. Se funcionar, não instale nada. Se o vídeo usar HEVC e não abrir, tente o VLC ou adicione um decodificador aos aplicativos do Windows.",
    "check_link": "Veja se o vídeo MP4 ou MOV usa HEVC ou H.264",
    "body": """
<h2>O que significam os erros 0xC00D5212 e 0xC00D36C4?</h2>
<p><code>0xC00D5212</code> · O Windows não encontrou um decodificador adequado para a reprodução. Esse código não identifica o HEVC por si só. Se a imagem aparecer sem som, verifique a <a href="/librecodec/pt/video-sem-som-dts-dolby/">faixa de áudio</a>.</p>
<p><code>0xC00D36C4</code> · O Windows não reconhece o tipo de fluxo. Compare o tamanho com o original e copie de novo se a transferência estiver incompleta. Se o arquivo estiver completo, veja os <a href="{home}#formats">formatos compatíveis</a>.</p>

<h2>Três opções, lado a lado</h2>
<div class="table"><table>
<thead><tr><th></th><th>Extensão da Microsoft</th><th>VLC</th><th>LibreCodec</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Confira o preço na loja</td><td>Grátis</td><td>Grátis</td></tr>
<tr><th>Funciona no Reprodutor Multimídia e no Fotos</th><td>Sim</td><td>Não, no VLC</td><td>Sim</td></tr>
<tr><th>Abre as fotos do iPhone no Fotos</th><td>Sim, com a extensão HEIF gratuita</td><td>Não</td><td>Sim</td></tr>
<tr><th>Miniaturas no Explorador de Arquivos</th><td>Sim</td><td>Não</td><td>Sim</td></tr>
<tr><th>HEVC em páginas da web no Edge</th><td>Sim</td><td>Não</td><td>Não</td></tr>
<tr><th>Som DTS, ProRes e outros</th><td>Não</td><td>Sim, no VLC</td><td>Sim</td></tr>
<tr><th>Assinado por uma empresa conhecida</th><td>Sim</td><td>Sim</td><td>Ainda não</td></tr>
</tbody></table></div>
<p>Para um único vídeo, experimente o <a href="https://www.videolan.org/vlc/">VLC</a>, que usa seus próprios decodificadores. Para abrir o arquivo nos aplicativos do Windows, compare as <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">extensões da Microsoft</a> com o LibreCodec. O preço na loja pode variar.</p>

<h2>Adicione o HEVC ao Windows com o LibreCodec</h2>
{install}
<p>Agora um clique duplo reproduz o vídeo no Reprodutor Multimídia, e o Explorador de Arquivos mostra a miniatura.</p>

<h2>Se um vídeo em 4K trava</h2>
<p>O LibreCodec usa a placa de vídeo quando ela sabe decodificar o vídeo, e o processador quando não sabe. Quase todas as placas dos últimos anos conhecem o HEVC de celulares e drones. Já as câmeras costumam gravar em 4:2:2, que muitas placas NVIDIA e AMD não conhecem. Nesse caso, a parte gráfica de um processador Intel pode assumir, se estiver ativada. A página <a href="{repo}/blob/main/docs/troubleshooting.md">Troubleshooting</a>, em inglês, mostra como descobrir.</p>

<h2>HEVC em páginas da web</h2>
<ul>
<li><strong>O Chrome e o Opera</strong> reproduzem sozinhos, se a sua placa de vídeo souber decodificar.</li>
<li><strong>O Firefox</strong> reproduz com o LibreCodec, na mesma condição.</li>
<li><strong>O Edge</strong> só aceita a extensão da Microsoft.</li>
</ul>
""",
    "faq": [
        ("Por que o meu iPhone grava em HEVC?", "Porque os arquivos ficam menores com a mesma qualidade. Para gravar em H.264 daqui em diante, abra no iPhone <em>Ajustes &gt; Câmera &gt; Formatos</em> e escolha <em>Mais Compatível</em>."),
        ("Posso converter os vídeos?", "Sim. O HandBrake, que é grátis, transforma em H.264. Leva tempo, e um pouco de qualidade se perde."),
        ("Funciona no Windows 10?", "Sim, a partir da versão 1809, de 64 bits."),
    ],
    "sources": [
        ("Microsoft: códigos de erro do Media Foundation (em inglês)", "https://github.com/microsoft/win32metadata/blob/5a6e088a7e520ebb6688e2fb98dddd1e293c52fc/generation/WinSDK/RecompiledIdlHeaders/um/Mferror.h"),
        ("Microsoft: codecs incluídos no Windows (em inglês)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: o Fotos não consegue exibir este tipo de arquivo (em inglês)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: mídias HEIF e HEVC em dispositivos Apple", "https://support.apple.com/pt-br/116944"),
    ],
}

HEIC = {
    "title": "Como abrir fotos HEIC no Windows 11 e 10 de graça",
    "description": "Abra as fotos HEIC do iPhone no Windows 11 ou 10. Confira se a cópia já está em JPEG e quais extensões o aplicativo Fotos usa, sem alterar o original.",
    "nav": "Abrir fotos HEIC",
    "h1": "Como abrir fotos HEIC no Windows 11 e 10",
    "answer": "Abra uma imagem no aplicativo Fotos. Se ela aparecer, você não precisa instalar nada. Se o aplicativo pedir uma extensão, verifique a cópia no PC: o iPhone pode ter convertido a foto para JPEG durante a transferência.",
    "check_link": "Confira se a foto está em HEIC, JPEG ou AVIF",
    "body": """
<h2>Por que o aplicativo Fotos pede uma extensão de vídeo?</h2>
<p>Um arquivo HEIC guarda uma imagem compactada com HEVC em um contêiner HEIF. Por isso a Microsoft indica <a href="https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type">duas extensões: HEIF e HEVC</a>. Elas podem já estar instaladas. Se o arquivo for JPEG, instalar HEVC não resolve o problema.</p>

<h2>Abra as fotos HEIC com o LibreCodec</h2>
{install}
<p>Agora as fotos HEIC abrem no Fotos, e o Explorador de Arquivos mostra as miniaturas. O mesmo vale para AVIF e JPEG XL, que cada vez mais sites usam.</p>

<h2>Se você só tem algumas fotos</h2>
<ul>
<li><strong>Copie com o cabo.</strong> O iPhone pode transformar as fotos em JPEG durante a cópia. Ele faz isso quando <em>Automático</em> está escolhido no fim de <em>Ajustes &gt; Apps &gt; Fotos</em>.</li>
<li><strong>Tire fotos em JPEG daqui em diante.</strong> No iPhone, abra <em>Ajustes &gt; Câmera &gt; Formatos</em> e escolha <em>Mais Compatível</em>. Os arquivos ficam maiores.</li>
<li><strong>Cuidado com conversores online.</strong> Eles funcionam, mas as suas fotos vão para o servidor de outra pessoa.</li>
</ul>

<h2>Se uma foto ainda não abrir</h2>
<ul>
<li>Feche o Fotos por completo e abra de novo.</li>
<li>Saia do Windows e entre outra vez, principalmente se outra pessoa instalou o LibreCodec neste PC.</li>
<li>Confira o arquivo: uma foto copiada pela metade não abre em lugar nenhum.</li>
</ul>
<p>Se mesmo assim ela não abrir, <a href="{repo}/issues">avise a gente</a>. De 466 fotos HEIC e AVIF de celulares, câmeras e coleções de teste, só sete não abrem, e elas foram danificadas de propósito.</p>
""",
    "faq": [
        ("Qual é a diferença entre HEIC e HEIF?", "HEIF é o contêiner, como uma caixa para imagens. Um arquivo HEIC é uma dessas caixas com imagens em HEVC. Um arquivo AVIF é a mesma ideia com AV1."),
        ("Posso salvar uma foto HEIC em JPEG?", "Sim. Abra no Fotos e use <em>Salvar como</em>. O LibreCodec só abre arquivos, não salva."),
        ("A foto perde qualidade?", "Não. A foto só é lida, e o arquivo continua como está."),
    ],
    "sources": [
        ("Microsoft: o Fotos não consegue exibir este tipo de arquivo (em inglês)", "https://support.microsoft.com/en-us/windows/apps/photos/photos-app-video-editor-error-can-t-view-this-file-type"),
        ("Apple: mídias HEIF e HEVC em dispositivos Apple", "https://support.apple.com/pt-br/116944"),
    ],
}

SOUND = {
    "title": "Vídeo sem som no Windows 11: AC-3, E-AC-3 e DTS",
    "description": "O vídeo MKV ou MP4 tem imagem, mas não tem som? Confira a faixa AC-3, E-AC-3 ou DTS e entenda por que o Dolby Digital pode faltar no Windows 11 24H2.",
    "nav": "Vídeo sem som",
    "h1": "O vídeo abre no Windows 11, mas sem som",
    "answer": "Se você também não ouve música, confira o volume e o dispositivo de saída. Se o problema ocorrer em um só vídeo, teste outra faixa de áudio. A falta de um decodificador é apenas uma das possíveis causas.",
    "body": """
<h2>Como identificar a faixa de áudio</h2>
<p>Abra o arquivo no <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a>. Confira o campo <em>Formato</em> na seção <em>Áudio</em> da faixa selecionada, não na seção Vídeo. MP4 e MKV são contêineres, não codecs de áudio.</p>

<h2>Que som o Windows 11 conhece</h2>
<div class="table" role="region" aria-label="Vídeo sem som" tabindex="0"><table>
<thead><tr><th scope="col">Formato</th><th scope="col">Onde aparece</th><th scope="col">Só o Windows 11</th><th scope="col">Com o LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">AAC, MP3, FLAC</th><td>Celulares, internet, música</td><td>Sim</td><td>Sim</td></tr>
<tr><th scope="row">Dolby Digital (AC-3)</th><td>Gravações de TV, DVDs, filmes</td><td>Não incluído por padrão desde a 24H2</td><td>Sim</td></tr>
<tr><th scope="row">Dolby Digital Plus (E-AC-3)</th><td>Arquivos MKV e MP4</td><td>Depende dos decodificadores instalados</td><td>Sim</td></tr>
<tr><th scope="row">DTS, DTS-HD</th><td>Filmes em Blu-ray, arquivos <code>.mkv</code></td><td>Não</td><td>Sim</td></tr>
<tr><th scope="row">Dolby TrueHD</th><td>Filmes em Blu-ray</td><td>Não</td><td>Sim</td></tr>
</tbody></table></div>

<h2 id="ac3">Por que o mesmo vídeo fica sem som em apenas um PC?</h2>
<p>Desde o Windows 11 24H2, o decodificador AC-3 pode faltar em uma instalação limpa. A atualização para a versão 24H2 o mantém se ele já estiver instalado. Alguns fabricantes de PCs também o incluem de fábrica.</p>
<p>Por exemplo, um filme tem uma faixa em inglês em AAC e outra em português em AC-3. Se você ouve a faixa em inglês, os alto-falantes funcionam. Selecione a faixa em português e confira o formato antes de mudar as configurações.</p>

<h2>Adicione os decodificadores que faltam</h2>
{install}
<p>Abra o filme de novo no Reprodutor Multimídia. O som deve estar lá.</p>

<h2>Se continuar mudo</h2>
<ul>
<li><strong>Escolha outra faixa de áudio.</strong> Filmes em vários idiomas têm mais de uma: procure o botão de idiomas e legendas no Reprodutor Multimídia.</li>
<li><strong>Feche o reprodutor por completo</strong> e abra de novo. Só então ele procura os novos decodificadores.</li>
<li><strong>Filmes protegidos</strong> de discos Blu-ray e de serviços de streaming não funcionam com o LibreCodec.</li>
</ul>

<h2 id="decoder">Confira o decodificador ativo após a instalação</h2>
<p>Abra um terminal na pasta de instalação do LibreCodec e execute <code>.\\lcctl.exe status</code>. Em <strong>AUDIO</strong>, procure o formato da faixa. Um traço na coluna do decodificador indica que a ferramenta não encontrou nenhum. Um nome, por si só, não garante que o arquivo seja reproduzido.</p>
<p>Para testar o arquivo, execute <code>.\\lcctl.exe probe "C:\\Videos\\film.mkv"</code> usando o caminho do seu arquivo. Se o áudio for decodificado, reabra o reprodutor e confira a faixa e o volume do aplicativo. O verificador do navegador identifica o formato do vídeo, não as faixas de áudio.</p>
""",
    "faq": [
        ("AC3 e EAC3 são a mesma coisa?", "Não. AC3 ou AC-3 indica Dolby Digital. EAC3, E-AC-3 ou DD+ indica Dolby Digital Plus. O LibreCodec decodifica os dois. A extensão do arquivo não informa qual faixa foi selecionada."),
        ("Posso converter o som?", "Sim. O HandBrake, que é grátis, cria uma cópia do filme com o som em AAC. Isso leva tempo para cada filme."),
        ("Funciona também com gravações de TV?", "Sim. O LibreCodec mostra também as legendas delas, inclusive o teletexto, que o Windows deixa de fora."),
    ],
    "sources": [
        ("Microsoft: codecs incluídos no Windows (em inglês)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: AC-3 e Windows 11 24H2", "https://support.microsoft.com/pt-br/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("LibreCodec: como identificar o decodificador ativo (em inglês)", "https://github.com/tiadiff/librecodecs-HEVC_HEIC_AV1_MPEG2_DTS/blob/main/docs/troubleshooting.md"),
    ],
}

JXL = {
    "title": "Como abrir arquivos JXL (JPEG XL) no Windows 11 e 10",
    "description": "Uma imagem .jxl não abre no Windows? Veja quais navegadores mostram JPEG XL, quando basta a extensão gratuita da Microsoft e o que usar no Windows 10.",
    "nav": "Abrir imagens JXL",
    "h1": "Como abrir arquivos JXL (JPEG XL) no Windows 11 e 10",
    "answer": "Para ver uma única imagem, arraste-a para o Chrome 155 ou o Firefox 158, ou para uma versão mais nova. Para o Fotos e o Explorador de Arquivos, a partir do Windows 11 24H2 existe a extensão gratuita da Microsoft. Ela não pode ser instalada no Windows 10 nem em versões anteriores do Windows 11: aí quem adiciona o JPEG XL é o LibreCodec.",
    "check_link": "Confira se uma imagem está em JPEG XL, JPEG ou HEIC",
    "body": """
<h2>Três opções, lado a lado</h2>
<div class="table" role="region" aria-label="Abrir imagens JXL" tabindex="0"><table>
<thead><tr><th scope="col">Do que você precisa</th><th scope="col">Chrome ou Firefox</th><th scope="col">Extensão da Microsoft</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Preço</th><td>Grátis</td><td>Grátis</td><td>Grátis</td></tr>
<tr><th scope="row">Windows 11 24H2 e posteriores</th><td>Sim</td><td>Sim</td><td>Sim</td></tr>
<tr><th scope="row">Windows 10 e Windows 11 até 23H2</th><td>Sim</td><td>Não</td><td>Sim</td></tr>
<tr><th scope="row">Abre as imagens no Fotos</th><td>Não, no navegador</td><td>Sim</td><td>Sim</td></tr>
<tr><th scope="row">Miniaturas no Explorador de Arquivos</th><td>Não</td><td>Sim</td><td>Sim</td></tr>
<tr><th scope="row">Adiciona também HEIC, HEVC e DTS</th><td>Não</td><td>Não</td><td>Sim</td></tr>
<tr><th scope="row">Assinado por uma empresa conhecida</th><td>Sim</td><td>Sim</td><td>Ainda não</td></tr>
</tbody></table></div>
<p>O Edge ainda não mostra JPEG XL. A versão 159 baixa o arquivo em vez de abri-lo.</p>

<h2>A partir do Windows 11 24H2, tente primeiro a da Microsoft</h2>
<p>Pressione <em>Win + R</em>, digite <code>winver</code> e veja a versão. A partir da 24H2, instale a <a href="https://apps.microsoft.com/detail/9mzprth5c0tb">JPEG XL Image Extension</a>, feche o Fotos e abra de novo. Se as imagens aparecerem, você não precisa de mais nada.</p>

<h2>No Windows 10 ou em um Windows 11 anterior, adicione o LibreCodec</h2>
{install}
<p>Abra a imagem no Fotos e procure a miniatura no Explorador de Arquivos. Os testes automáticos rodam no Windows 11 e no Windows Server. Se uma imagem não abrir no Windows 10, <a href="{repo}/issues">conte para nós</a>.</p>

<h2>Se a imagem ainda não abrir</h2>
<ul>
<li><strong>Não mude o nome para <code>.jpg</code>.</strong> O nome muda, o formato de dentro não.</li>
<li><strong>Confira o que ela é.</strong> O <a href="{check}">verificador de formatos</a> reconhece JPEG XL no navegador, sem enviar a imagem.</li>
<li><strong>Saia do Windows e entre de novo</strong> se as miniaturas não aparecerem logo depois da instalação.</li>
</ul>
""",
    "faq": [
        ("JXL é a mesma coisa que JPEG?", "Não. O JPEG XL é um formato mais novo. Um JPEG pode ser guardado em um arquivo JXL sem perder nada, mas os programas que só conhecem JPEG não conseguem lê-lo."),
        ("Posso transformar uma imagem JXL em JPEG?", "Sim. Abra no Fotos e use <em>Salvar como</em>. O LibreCodec só abre arquivos, não salva."),
        ("Já tenho a extensão da Microsoft. Preciso do LibreCodec?", "Para JPEG XL, não. Ele serve para o que a extensão não inclui, como fotos HEIC, vídeos HEVC e som DTS."),
    ],
    "sources": [
        ("Microsoft Store: JPEG XL Image Extension", "https://apps.microsoft.com/detail/9mzprth5c0tb"),
        ("Chrome for Developers: JPEG XL no Chrome (em inglês)", "https://developer.chrome.com/blog/jpeg-xl-in-chrome"),
        ("Firefox 158: notas da versão (em inglês)", "https://www.firefox.com/en-US/firefox/158.0/releasenotes/"),
        ("JPEG XL: novidades sobre Windows, Chrome e Firefox (em inglês)", "https://jpegxl.com/news/"),
    ],
}

AV1 = {
    "title": "Como reproduzir vídeos AV1 no Windows 11 e 10 de graça",
    "description": "Um vídeo AV1 não abre no Windows? Confira o codec, compare a extensão da Microsoft, o VLC e o LibreCodec e veja se a sua placa de vídeo decodifica AV1.",
    "nav": "Reproduzir vídeos AV1",
    "h1": "Como reproduzir vídeos AV1 no Windows 11 e 10",
    "answer": "Tente abrir o vídeo primeiro: alguns PCs já têm um decodificador AV1. Se faltar, a extensão gratuita da Microsoft o adiciona pela loja, e o VLC traz o próprio. O LibreCodec adiciona o AV1 sem passar pela loja, junto com HEVC e DTS.",
    "check_link": "Veja se o vídeo MP4 ou MOV usa AV1 ou HEVC",
    "body": """
<h2>É mesmo AV1?</h2>
<p>A extensão do arquivo não diz. Um <code>.mp4</code>, <code>.mkv</code> ou <code>.webm</code> pode conter AV1, HEVC, VP9 ou H.264. O <a href="{check}">verificador de formatos</a> lê MP4 e MOV no navegador. Para MKV e WebM, abra o arquivo no <a href="https://mediaarea.net/en/MediaInfo">MediaInfo</a> e confira o campo <em>Formato</em> na seção <em>Vídeo</em>.</p>

<h2>Três opções, lado a lado</h2>
<div class="table" role="region" aria-label="Reproduzir vídeos AV1" tabindex="0"><table>
<thead><tr><th scope="col">Do que você precisa</th><th scope="col">Extensão da Microsoft</th><th scope="col">VLC</th><th scope="col">LibreCodec</th></tr></thead>
<tbody>
<tr><th scope="row">Preço</th><td>Grátis</td><td>Grátis</td><td>Grátis</td></tr>
<tr><th scope="row">Funciona no Reprodutor Multimídia e no Fotos</th><td>Sim</td><td>Não, no VLC</td><td>Sim</td></tr>
<tr><th scope="row">Miniaturas no Explorador de Arquivos</th><td>Sim</td><td>Não</td><td>Sim</td></tr>
<tr><th scope="row">Instala sem a Microsoft Store</th><td>Não</td><td>Sim</td><td>Sim</td></tr>
<tr><th scope="row">HEVC, DTS, ProRes e outros</th><td>Não</td><td>Sim, no VLC</td><td>Sim</td></tr>
<tr><th scope="row">Assinado por uma empresa conhecida</th><td>Sim</td><td>Sim</td><td>Ainda não</td></tr>
</tbody></table></div>
<p>Se só falta o AV1, comece pela <a href="https://apps.microsoft.com/detail/9mvzqvxjbq9v">AV1 Video Extension</a>. Para um único vídeo, o <a href="https://www.videolan.org/vlc/">VLC</a> basta.</p>

<h2>Adicione o AV1 ao Windows com o LibreCodec</h2>
{install}
<p>Feche o Reprodutor Multimídia e abra o vídeo de novo.</p>

<h2 id="graphics-card">Quais placas de vídeo decodificam AV1</h2>
<p>Com uma destas, o vídeo roda sem pesar no processador:</p>
<ul>
<li><strong>Intel:</strong> a parte gráfica dos processadores Core a partir da 11ª geração e as placas Arc.</li>
<li><strong>NVIDIA:</strong> GeForce RTX série 30 e posteriores.</li>
<li><strong>AMD:</strong> Radeon RX série 6000 e posteriores, menos a RX 6400 e a RX 6500 XT.</li>
</ul>
<p>O LibreCodec também mostra o que o seu PC sabe fazer. Abra um terminal na pasta de instalação, execute <code>.\\lcctl.exe status</code> e procure <code>av1</code> em <strong>GPU DECODING</strong>.</p>

<h2>Se o vídeo trava</h2>
<p>Sem uma placa adequada, quem trabalha é o processador. O 4K a 60 quadros por segundo pode ser demais para um modelo antigo: procure uma versão em 1080p. Se a placa for adequada, atualize primeiro o driver.</p>
""",
    "faq": [
        ("AV1 e AVIF são a mesma coisa?", "São parentes. O AV1 comprime vídeo, e o AVIF é um formato de imagem que usa o mesmo método. O LibreCodec abre os dois."),
        ("O LibreCodec ajuda com AV1 em páginas da web?", "No Firefox, sim: se a sua placa de vídeo conhece AV1, ela faz o trabalho no lugar do processador. O Chrome tem o próprio decodificador."),
        ("Posso converter o vídeo?", "Sim. O HandBrake, que é grátis, transforma em H.264. Leva tempo, e um pouco de qualidade se perde."),
    ],
    "sources": [
        ("Microsoft: codecs incluídos no Windows (em inglês)", "https://learn.microsoft.com/en-us/windows/apps/develop/media-authoring-processing/supported-codecs"),
        ("Microsoft: mais codecs na loja (em inglês)", "https://support.microsoft.com/en-us/windows/apps/windowsmediaplayer/troubleshoot-windows-media-player-errors"),
        ("Intel: AV1 a partir da 11ª geração (em inglês)", "https://www.intel.com/content/www/us/en/support/articles/000092831/graphics.html"),
        ("NVIDIA: AV1 nas GeForce RTX 30 (em inglês)", "https://www.nvidia.com/en-us/geforce/news/rtx-30-series-av1-decoding/"),
        ("AMD: Radeon RX 6500 XT, sem decodificação de AV1 (em inglês)", "https://www.amd.com/en/products/graphics/desktops/radeon/6000-series/amd-radeon-rx-6500-xt.html"),
    ],
}


# The file format checker runs locally in the browser.
CHECK = {
    "title": "Identifique o formato de fotos e vídeos: HEIC, HEVC ou H.264",
    "description": "Seu vídeo MP4 ou MOV usa AV1, HEVC ou H.264? Diferencie também JPEG XL de JPEG, HEIC e AVIF. Confira no navegador sem enviar o arquivo.",
    "nav": "Identificar o formato",
    "h1": "HEIC ou JPEG? HEVC ou H.264?",
    "link": "Verifique o formato de uma foto ou de um vídeo",
    "lead": "Escolha uma foto ou um vídeo. O navegador lê os cabeçalhos do arquivo sem depender do nome ou da extensão.",
    "select": "Escolher arquivo",
    "drop": "ou solte aqui",
    "private": "O arquivo fica no seu dispositivo. Não é preciso enviar nem instalar nada.",
    "noscript": "Para verificar um arquivo, ative o JavaScript em um navegador recente. O exemplo e os guias continuam disponíveis sem ele.",
    "demo": "Exemplo",
    "actual": "Seu arquivo",
    "reset": "Limpar",
    "examples": "Teste um exemplo",
    "codec": "Codificação",
    "tag": "Código",
    "photo": "Imagens",
    "video": "Vídeos",
    "busy": "Lendo cabeçalhos…",
    "unknown": "Formato não identificado",
    "unreadable": "Falha na leitura",
    "single": "Escolha só um arquivo",
    "advice": {
        "av1": "A primeira faixa de vídeo usa AV1. O código é av01, com um zero. Não confunda com avc1, que indica H.264.",
        "jxl": "A imagem está no formato JPEG XL. Mudar a extensão de .jxl para .jpg não converte a imagem em JPEG.",
        "heic": "Esta imagem HEIF usa HEVC. Se o aplicativo Fotos do Windows não abrir a imagem, verifique o suporte aos dois formatos.",
        "avif": "AVIF usa AV1, não HEVC. Tente abrir a foto em um navegador atualizado antes de instalar um codec.",
        "heif": "O código identifica um contêiner HEIF, mas não indica como a imagem foi compactada.",
        "image": "Este formato não exige HEVC. Se a imagem não abrir, tente outro visualizador ou copie o original novamente.",
        "hevc": "A primeira faixa de vídeo usa HEVC, também conhecido como H.265. Se a imagem não aparecer, compare as opções para Windows.",
        "video": "A primeira faixa de vídeo usa um codec diferente de HEVC. Se a imagem aparecer sem som, verifique o áudio.",
        "container": "O contêiner foi reconhecido, mas nenhum codec de vídeo foi identificado. Talvez o arquivo só tenha áudio.",
        "unknown": "Os cabeçalhos não são conclusivos ou o formato não é compatível. Isso não significa que o arquivo esteja danificado.",
        "unreadable": "Verifique se o arquivo está disponível neste dispositivo e selecione-o novamente.",
        "single": "Para comparar vários arquivos, selecione um de cada vez."
    },
    "faq": [
        [
            "O que a página lê?",
            "Ela lê no máximo 8 KiB em pequenos blocos, procurando assinaturas de imagens e códigos de formato. Ela não reproduz, altera nem guarda o arquivo."
        ],
        [
            "Por que a extensão não basta?",
            "Uma foto do iPhone pode ser convertida em JPEG durante a transferência. MP4 e MOV são contêineres: o vídeo pode usar HEVC, H.264 ou outro codec. A verificação considera a cópia que o navegador recebe."
        ],
        [
            "O resultado indica se o arquivo vai abrir?",
            "Não. Em vídeos, só a primeira descrição da primeira faixa de vídeo é lida. O áudio, os codecs instalados e a integridade do arquivo não são verificados. A ferramenta não identifica MKV nem WebM."
        ]
    ]
}

WORKSHOP = {
    "index": "Guias por tipo de arquivo",
    "version": "A partir do LibreCodec 0.16.0",
    "how": "Faça o teste no seu PC",
    "gallery": "Galeria de testes do LibreCodec",
    "pair": [
        "Antes: ícones genéricos para as fotos da Canon e da Fujifilm",
        "Depois: miniaturas na mesma pasta"
    ],
    "articles": {
        "raw": {
            "slug": "abrir-fotos-raw-windows-11",
            "nav": "Fotos RAW",
            "title": "Como abrir imagens RAW no Fotos do Windows 11",
            "description": "Veja fotos RAW da Canon, Nikon, Sony e Fujifilm no Windows 11. Confira o arquivo original e saiba quando usar um programa de revelação.",
            "answer": "Não é preciso converter um RAW para visualizá-lo. O Fotos pode exibir a imagem que a câmera gravou dentro do arquivo. Isso é diferente de revelar os dados do sensor.",
            "steps": [
                "Copie um original CR3, NEF, ARW, RAF, ORF ou RW2 para o PC. Guarde também os arquivos auxiliares.",
                "Clique com o botão direito na foto e escolha Abrir com → Fotos. Se ela já abre, não precisa mudar nada.",
                "Se o Fotos não reconhecer o formato, instale o LibreCodec, feche o Fotos e abra a mesma imagem. A extensão RAW da Microsoft continua com prioridade nos formatos que reconhece."
            ],
            "question": "Por que as cores mudam no editor?",
            "reply": "A câmera cria a prévia com seus próprios ajustes. O programa de revelação pode aplicar outro perfil. Use o RAW original para ajustar o balanço de branco e a exposição.",
            "caption": "Teste do projeto: o Fotos abre um CR3 de uma Canon EOS R3.",
            "alt": "O Fotos mostra um robô cinza na imagem Canon EOS R3.cr3."
        },
        "proraw": {
            "slug": "abrir-apple-proraw-dng-windows",
            "nav": "Apple ProRAW",
            "title": "Como abrir fotos Apple ProRAW e DNG do iPhone no Windows 11",
            "description": "Uma foto ProRAW não abre no PC? Transfira o DNG original do iPhone e veja por que a compressão JPEG XL faz diferença nos DNG mais recentes.",
            "answer": "O Apple ProRAW usa a extensão .dng, mas nem todo DNG é ProRAW. Alguns iPhones gravam JPEG XL dentro de um DNG 1.7. Um leitor para DNG mais antigo pode não funcionar.",
            "steps": [
                "Transfira o original sem alterações do iPhone ou do iCloud. Espere o download terminar antes de abrir o Fotos.",
                "No Explorador de Arquivos, escolha Exibir → Mostrar → Extensões de nomes de arquivos. Se aparecer .jpg ou .heic, recupere o original em vez de renomear a cópia.",
                "Abra o DNG no Fotos com o LibreCodec instalado. Se só o DNG antigo abrir, teste o novo em um editor compatível com ProRAW."
            ],
            "question": "A miniatura comprova que a foto é ProRAW?",
            "reply": "Não. Outros celulares também criam DNG. Confira o formato no Fotos do iPhone. Para editar os dados ProRAW, use um editor compatível.",
            "caption": "A pasta de teste contém um DNG do iPhone 12 Pro, outro do Nexus 5X e uma amostra DNG 1.7 separada.",
            "alt": "Na linha central, a paisagem do iPhone e o teclado do Nexus são arquivos DNG."
        },
        "camera": {
            "slug": "miniaturas-cr3-nef-arw-explorador",
            "nav": "Miniaturas RAW",
            "title": "Miniaturas CR3, NEF e ARW no Explorador do Windows 11",
            "description": "Só aparecem ícones nas fotos da Canon, Nikon ou Sony? Use um JPEG para distinguir um ajuste do Explorador de um problema no formato RAW.",
            "answer": "Coloque um JPEG e um RAW na mesma pasta local. Se faltarem as duas miniaturas, verifique a exibição. Se faltar apenas a do RAW, confira a compatibilidade com a câmera.",
            "steps": [
                "No Explorador de Arquivos, escolha Exibir → Ícones grandes. O painel de visualização é um recurso diferente.",
                "Em Opções de Pasta → Modo de Exibição, desmarque a opção de sempre mostrar ícones e nunca miniaturas. Baixe os arquivos da nuvem.",
                "Abra o CR3, NEF ou ARW no Fotos. Depois de instalar o LibreCodec, abra a pasta novamente e compare o resultado."
            ],
            "question": "Por que só faltam as miniaturas de uma câmera?",
            "reply": "A mesma extensão pode conter dados diferentes conforme o modelo. Compare dois originais e anote o modelo e o modo de captura. Não apague as fotos para atualizar as miniaturas.",
            "caption": "A mesma pasta antes e depois. As imagens da Canon e da Fujifilm aparecem; o DNG do iPhone já tinha miniatura. Selecione uma imagem para ampliá-la."
        },
        "office": {
            "slug": "miniaturas-word-excel-powerpoint-sem-office",
            "nav": "Miniaturas do Office",
            "title": "Miniaturas do Word, Excel e PowerPoint sem instalar o Office",
            "description": "Veja miniaturas DOCX, XLSX e PPTX no Explorador de Arquivos do Windows 11 sem o Office. Entenda por que alguns documentos só mostram um ícone.",
            "answer": "O LibreCodec pode exibir o início de um documento no lugar do ícone genérico. Não é preciso instalar o Word, o Excel ou o PowerPoint para reconhecer o arquivo na pasta.",
            "steps": [
                "Escolha um DOCX, XLSX ou PPTX local sem senha. Compare com uma foto que já tenha miniatura.",
                "Ative os ícones extra grandes no Explorador. Procure a primeira página, as primeiras células ou o primeiro slide, não o painel de visualização.",
                "Se ainda aparecer um ícone, teste outro documento do mesmo tipo. Uma senha ou um arquivo danificado pode impedir a exibição."
            ],
            "question": "Posso ler e editar todas as páginas?",
            "reply": "Não. A miniatura ajuda a escolher o arquivo. Para conferir fórmulas, layout e outras páginas, abra o documento em um aplicativo compatível.",
            "caption": "Células A1:D4 da planilha de teste, não uma captura de tela. As primeiras linhas permitem reconhecer a tabela."
        },
        "cad": {
            "slug": "miniaturas-cad-3d-step-stl-3mf",
            "nav": "CAD e 3D",
            "title": "Miniaturas CAD e 3D de STEP, STL e 3MF no Explorador de Arquivos",
            "description": "Identifique peças e montagens no Windows 11. Saiba quando o LibreCodec desenha o modelo e quando precisa de uma imagem salva pelo programa CAD.",
            "answer": "Em STEP e STL, a vista pode ser gerada a partir da geometria. Alguns formatos nativos, como o FCStd do FreeCAD, precisam de uma imagem incorporada ao documento.",
            "steps": [
                "Baixe o modelo e as peças vinculadas. Ative os ícones extra grandes no Explorador e compare um .step ou .stp com um .stl ou .3mf.",
                "Se só o arquivo exportado tiver miniatura, confira se o programa CAD salva a prévia no documento.",
                "No FreeCAD, ative a opção de salvar a miniatura e salve uma cópia de teste. Atualize a pasta e compare as versões."
            ],
            "question": "A miniatura indica se a peça pode ser impressa?",
            "reply": "Não. Verifique unidades, medidas, paredes e malha no CAD ou no fatiador. Uma imagem incorporada também pode estar desatualizada.",
            "caption": "Imagens incorporadas de peças e montagens de teste. Não são vistas geradas a partir de STEP.",
            "alt": "Grade de peças mecânicas com uma alavanca e uma caixa."
        },
        "midi": {
            "slug": "reproduzir-midi-karaoke-kar-windows",
            "nav": "MIDI e karaokê",
            "title": "Como tocar MIDI e karaokê KAR com letra no Windows 11",
            "description": "Abra MID, MIDI, RMI e KAR no Reprodutor Multimídia. Veja por que algumas músicas mostram a letra sincronizada e outras só tocam os instrumentos.",
            "answer": "Um MIDI contém notas e instruções, não uma voz gravada. O LibreCodec usa os instrumentos do Windows e exibe a letra no tempo certo se o arquivo a incluir.",
            "steps": [
                "Copie um arquivo .mid, .midi, .rmi ou .kar para o PC. Escolha Abrir com → Reprodutor Multimídia.",
                "Para testar o karaokê, escolha um KAR com letra sincronizada. Observe a linha destacada e a seguinte.",
                "Avance para outra estrofe. Se ouvir apenas a música, compare com um KAR que tenha letra."
            ],
            "question": "É possível extrair a letra de um MP3?",
            "reply": "Não. O recurso lê eventos de texto do MIDI. Não transcreve o áudio nem separa a voz dos instrumentos.",
            "caption": "Teste com Fra Martino: a linha atual fica em destaque e as próximas continuam visíveis.",
            "alt": "O Reprodutor Multimídia mostra “Fra Martino” em amarelo acima de “campanaro”."
        },
        "av2": {
            "slug": "reproduzir-video-av2-windows-11",
            "nav": "Vídeo AV2",
            "title": "Como reproduzir vídeo AV2 no Windows 11 e distinguir do AV1",
            "description": "Confira o codec de um MP4, MKV ou WebM, abra o vídeo AV2 com o LibreCodec e investigue travamentos em alta resolução ou com 10 bits.",
            "answer": "AV2 e AV1 são codecs diferentes. A extensão .mp4 indica o contêiner, não o codec de vídeo. O LibreCodec usa o dav2d para decodificar AV2 na CPU.",
            "steps": [
                "Abra o arquivo no MediaInfo. Em Vídeo, confira se aparece AV2 e anote a resolução, os quadros por segundo e a profundidade de cor.",
                "Após instalar o LibreCodec, abra uma cópia local no Reprodutor Multimídia. Além de MP4, MKV e WebM, você pode encontrar IVF, OBU e .av2.",
                "Se a imagem travar, compare com um vídeo AV2 menor e acompanhe o uso da CPU. Alta resolução e 10 bits podem exigir mais tempo por quadro."
            ],
            "question": "A extensão AV1 também serve para AV2?",
            "reply": "Não. É necessário um decodificador AV2. Se a imagem estiver fluida, mas sem som, verifique a faixa de áudio separadamente.",
            "caption": "Amostra do projeto: MP4 é o contêiner e AV2 é o fluxo de vídeo. Os 30 quadros não medem o desempenho do PC."
        }
    }
}
