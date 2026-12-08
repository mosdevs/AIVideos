import json
import pathlib
import re
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).parent
SOURCES = {
    'watchdust': 'https://www.youtube.com/@watchdust/videos?hl=en',
    'whatif': 'https://www.youtube.com/@WhatIfScienceShow/videos?hl=en',
}

def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)

rows = []
manifest = []
for stem, source in SOURCES.items():
    path = ROOT / f'{stem}-public-listing.html'
    raw = path.read_text(encoding='utf-8')
    match = re.search(r'var ytInitialData = (.*?);</script>', raw)
    if not match:
        print(stem, 'no public listing data')
        continue
    data = json.loads(match.group(1))
    metadata = data.get('metadata', {}).get('channelMetadataRenderer', {})
    name = metadata.get('title', stem)
    channel_rows = []
    seen = set()
    for obj in walk(data.get('contents', {})):
        item = obj.get('lockupViewModel')
        if not item or item.get('contentType') != 'LOCKUP_CONTENT_TYPE_VIDEO':
            continue
        vid = item.get('contentId')
        if vid in seen:
            continue
        meta = item['metadata']['lockupMetadataViewModel']
        title = meta['title']['content']
        parts = [part for row in meta['metadata']['contentMetadataViewModel']['metadataRows'] for part in row.get('metadataParts', [])]
        views_part = next((part for part in parts if 'view' in part.get('accessibilityLabel', '').lower() or part.get('leadingIcon', {}).get('name') == 'PLAY_ARROW_OUTLINED'), None)
        if not views_part:
            continue
        display = views_part['text']['content']
        count = re.search(r'([\d.,]+)\s*([KMB]?)', display)
        if not count:
            continue
        scale = {'K':1000, 'M':1000000, 'B':1000000000, '':1}[count[2]]
        views = int(float(count[1].replace(',', '')) * scale)
        age = next((part['text']['content'] for part in parts if 'ago' in part.get('text', {}).get('content', '')), '')
        duration_text = ''
        for nested in walk(item.get('contentImage', {})):
            badge = nested.get('thumbnailBadgeViewModel')
            if badge and re.fullmatch(r'[\d:]+', badge.get('text', '')):
                duration_text = badge['text']
                break
        seconds = 0
        for component in duration_text.split(':'):
            if component:
                seconds = seconds*60 + int(component)
        row = {'channel': name, 'title': title, 'views': views, 'url': f'https://www.youtube.com/watch?v={vid}', 'duration': seconds, 'views_display': display, 'views_accessibility': views_part.get('accessibilityLabel'), 'published_relative': age, 'source_listing': source, 'listing_position': len(channel_rows)+1, 'observed_utc': '2026-12-07', 'rounded_public_count': True}
        channel_rows.append(row)
        seen.add(vid)
    rows.extend(channel_rows)
    manifest.append({'channel': name, 'channel_id': metadata.get('externalId'), 'source': source, 'sample': 'first public videos page, default latest order, no continuation, no Shorts tab', 'count': len(channel_rows), 'snapshot': path.name})
    print(name, len(channel_rows))
(ROOT / 'viral-collected.json').write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding='utf-8')
(ROOT / 'viral-sampling.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print('Total', len(rows))
