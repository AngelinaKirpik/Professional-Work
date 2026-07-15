import requests
import bs4


KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/articles/'
try:
    response = requests.get(URL)
    soup = bs4.BeautifulSoup(response.text, features='lxml')
except requests.exceptions.RequestException as error:
    print(f"Ошибка при загрузке страницы: {error}")
    exit()

articles_block = soup.select_one('div.tm-articles-subpage')
if articles_block is None:
    print("Блок со статьями не найден")
    exit()
articles_list = articles_block.select('div.tm-articles-list')
if not articles_list:
    print("Список статей не найден")
    exit()
articles = articles_list[0].select('div.article-snippet')
if not articles:
    print("Статьи не найдены")
    exit()
data = []
for article in articles:
    preview_elem = article.select_one(
        'div.article-formatted-body.article-formatted-body.article-formatted-body_version-2')
    if preview_elem is None:
        preview_text = ""
    else:
        preview_text = preview_elem.text.strip().lower()

    link_div = article.select_one('h2.tm-title.tm-title_h2')
    if link_div is None:
        continue
    link_elem = link_div.select_one('a')

    if link_elem is None:
        continue
    link = 'https://habr.com' + link_elem['href']
    try:
        response = requests.get(link)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"Ошибка при загрузке статьи: {error}")
        continue

    article_soup = bs4.BeautifulSoup(response.text, features='lxml')
    title_elem = article_soup.select_one('h1')
    if title_elem is None:
        continue
    title = title_elem.text.strip()

    time_elem = article_soup.select_one('time')
    if time_elem is None:
        time = "Дата не указана"
    else:
        time = time_elem['title']

    text_elem = article_soup.select_one('div.article-body')
    if text_elem is None:
        continue
    text = text_elem.text.strip()

    found_keywords = []
    for keyword in KEYWORDS:
        keyword_lower = keyword.lower()
        if (keyword_lower in preview_text or
            keyword_lower in text.lower() or
            keyword_lower in title.lower()):
            found_keywords.append(keyword)
    if found_keywords:
        data.append({
            'time': time,
            'title': title,
            'link': link
        })
print(f'Всего найдено {len(data)} статей.')
print('=' * 50)
print('Статьи:')
for item in data:
    print(f'<{item['time']}> – <{item['title']}> – <{item['link']}>')

