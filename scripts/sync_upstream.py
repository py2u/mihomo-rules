from pathlib import Path
import ssl
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
SCENES_DIR = ROOT / 'mihomo' / 'scenes'
GEO_DIR = ROOT / 'mihomo' / 'geo'

SCENES: tuple[str, ...] = (
    'private_direct.yaml',
    'cn_direct.yaml',
    'network_test.yaml',
    'sensitive_ai.yaml',
    'general_ai.yaml',
    'apple_intelligence_route.yaml',
    'streaming_media.yaml',
    'youtube_media.yaml',
    'telegram.yaml',
    'apple_private_relay_route.yaml',
    'apple_global.yaml',
    'mainstream_proxy.yaml',
)

GEO_FILES: dict[str, str] = {
    'geosite-cn.mrs': 'https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/cn.mrs',
    'geoip-cn.mrs': 'https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geoip/cn.mrs',
}

HRULES_SCENE_BASE = 'https://raw.githubusercontent.com/hcloudlab/Hrules/main/mihomo/scenes'


def _download(url: str, dest: Path) -> int:
    """下载单个规则文件并校验非空，返回写入字节数。"""
    dest.parent.mkdir(parents=True, exist_ok=True)
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={'User-Agent': 'mihomo-rules-sync/1.0'})
    with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
        if resp.status != 200:
            raise RuntimeError(f'Unexpected HTTP {resp.status} for {url}')
        data = resp.read()
    if not data:
        raise RuntimeError(f'Empty response body for {url}')
    dest.write_bytes(data)
    return len(data)


def sync_all() -> None:
    """同步全部上游场景规则集与 MetaCubeX Geo 数据库。"""
    for name in SCENES:
        url = f'{HRULES_SCENE_BASE}/{name}'
        size = _download(url, SCENES_DIR / name)
        print(f'[scene] {name:34s} {size:>8d} bytes')

    for filename, url in GEO_FILES.items():
        size = _download(url, GEO_DIR / filename)
        print(f'[geo]   {filename:34s} {size:>8d} bytes')


if __name__ == '__main__':
    sync_all()
