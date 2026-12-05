"""Apply checked-in catalogue updates without game files or third-party tools.

The JSON updates contain verified item metadata, not extracted game binaries.
Running this repeatedly preserves the same catalogue bytes.
"""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
path = root / 'editor-catalogue.json'
data = json.loads(path.read_text(encoding='utf-8'))
items = {item['Key']: item for item in data['Items']}
if len(items) != len(data['Items']):
    raise ValueError('Duplicate keys in the existing catalogue')
for update_path in sorted((root / 'catalogue-updates').glob('*.json')):
    update = json.loads(update_path.read_text(encoding='utf-8'))
    additions = update['Additions']
    if len({item['Key'] for item in additions}) != len(additions):
        raise ValueError('Duplicate update keys: ' + str(update_path))
    for item in additions:
        items[item['Key']] = item
    data['Version'] = update['Version']
    data['GameBuild'] = update['GameBuild']
    data['GameVersion'] = update['GameVersion']
    data['CheckedDate'] = update['CheckedDate']
data['Items'] = list(items.values())
path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('Catalogue:', data.get('Version'), '-', len(data['Items']), 'entries; Steam build', data.get('GameBuild'))
