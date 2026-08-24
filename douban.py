# 功能：
# - 指定起始页和结束页
# - 分页获取豆瓣热门电影数据
# - 将 API 返回的 JSON 数据保存到本地
# - cookie需自行添加(不过测试后貌似不需要cookie也能运行）

import json
import urllib.parse
from urllib import request


def get_url(page):
    page_data = {'start': (page - 1) * 20, 'limit': 20}
    data = urllib.parse.urlencode(page_data)
    url = f'https://m.douban.com/rexxar/api/v2/subject/recent_hot/movie?{data}'
    return url


def object_a(get_url):
    headers = {'user-agent':
                   'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                   'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36',
               'referer': 'https://movie.douban.com/explore',
               'cookie': ''}
    object_ = urllib.request.Request(get_url, headers=headers)
    return object_


def open_url(get_url):
    with urllib.request.urlopen(get_url) as Open:
        Open_a = Open.read().decode('utf-8')
        return Open_a


def dow_load(page, _open):
    data = json.loads(_open)
    dow = open('douban' + str(page) + '.json', 'w', encoding='utf-8')
    json.dump(data, dow, ensure_ascii=False, indent=4)
    dow.close()  # 写入文件本身返回None，所以不需要return返回值


start = int(input('起始页：'))
over = int(input('结束页：'))
for page in range(start, over + 1):
    url = get_url(int(page))
    Object = object_a(url)
    try:
        _open = open_url(Object)
        dow_load(page, _open)
    except urllib.error.HTTPError as e:
        print(f"第 {page} 页请求失败：{e}")
        continue