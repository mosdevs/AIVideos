import concurrent.futures
import html
import json
import pathlib
import re
import urllib.request

root = pathlib.Path(__file__).parent
ranked = json.loads((root/'viral-ranked.json').read_text(encoding='utf-8'))['outliers'][:5]

def get(row):
    req = urllib.request.Request(row['url']+'&hl=en', headers={'User-Agent':'Mozilla/5.0'})
    raw = urllib.request.urlopen(req, timeout=25).read().decode('utf-8')
    match = re.search(r'var ytInitialPlayerResponse = (.*?);(?:var |</script>)',raw)
    result = dict(row)
    if match:
        try:
            player = json.loads(match.group(1))
            details = player.get('videoDetails',{})
            result['public_watch_details'] = {key:details.get(key) for key in ['title','shortDescription','viewCount','lengthSeconds','author']}
            root.joinpath('watch-'+row['url'].split('=')[-1]+'.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
            return result
        except json.JSONDecodeError:
            pass
    result['description_fallback'] = html.unescape(next(iter(re.findall(r'<meta name="description" content="(.*?)"',raw)),''))
    return result

with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(get,ranked))
(root/'viral-top5-public-details.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
for row in results:
    print(row['channel'],row['title'])
    print(str(row.get('public_watch_details',row.get('description_fallback')))[:2600])
