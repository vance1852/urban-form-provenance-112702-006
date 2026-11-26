"""读取本地工程资料并检查交付文件之间的关联。"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
FILES = ['shared/remarks.form', 'shared/base.form', 'district/east.form', 'district/west.form', 'district/south.form', 'workspace.json', 'editor-session.ndjson']


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def lines(name):
    return [json.loads(line) for line in (ROOT / name).read_text(encoding='utf-8').splitlines() if line.strip()]


def inspect():
    events = lines('editor-session.ndjson')
    patch = next(r for r in events if r['op'] == 'edit')
    paragraph = (ROOT / patch['doc']).read_text(encoding='utf-8').splitlines()[patch['start'][0]]
    raw = paragraph.encode('utf-16-le')
    assert raw[patch['start'][1] * 2:patch['end'][1] * 2].decode('utf-16-le') == '${mark}'
    actions = next(r for r in events if r.get('feature') == 'actions')
    stale = next(r for r in events if r['op'] == 'apply')
    assert actions['id'] == stale['request'] and actions['rev'] < stale['rev']
    assert all((ROOT / f).is_file() for f in read('workspace.json')['forms'])
    return f'{len(events)} 条编辑器事件，含 UTF-16 文档编辑与跨修订引用'


if __name__ == '__main__':
    print(inspect())
