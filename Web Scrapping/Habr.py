import requests
import bs4


KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/articles/'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
try:
    response = requests.get(URL, headers=headers)
    response.raise_for_status()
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

base_data = []      # для базового задания (превью)
full_data = []      # для дополнительного задания (полный текст)
all_data = []       # все статьи

for article in articles:
    link_div = article.select_one('h2.tm-title.tm-title_h2')
    if link_div is None:
        continue
    link_elem = link_div.select_one('a')
    if link_elem is None:
        continue

    link = 'https://habr.com' + link_elem['href']

    title = link_elem.text.strip().lower()

    time_elem = article.select_one('time')
    if time_elem is None:
        time = "Дата не указана"
    else:
        time = time_elem['title']

    text_elem = article.select_one(
        'div.article-formatted-body.article-formatted-body.article-formatted-body_version-2')
    if text_elem is None:
        continue
    text = text_elem.text.strip().lower()

    hubs_list = []
    hubs = article.select('div.tm-publication-hubs a.tm-publication-hub__link')
    if hubs:
        for hub in hubs:
            hubs_list.append(hub.text.strip().lower())

    hubs_text = ' '.join(hubs_list)

    labels_list = []
    labels = article.select('div.tm-article-labels .publication-label')
    if labels:
        for label in labels:
            labels_list.append(label.text.strip().lower())

    labels_text = ' '.join(labels_list)

    full_list = [title, text, hubs_text, labels_text]
    full_text = ' '.join(full_list)


    found_keywords_in_preview = []
    for keyword in KEYWORDS:
        if keyword.lower() in full_text:
            found_keywords_in_preview.append(keyword)

    if found_keywords_in_preview:
        base_data.append({
            'time': time,
            'title': title,
            'link': link,
            'keywords': found_keywords_in_preview,
            'source': 'превью'
        })

    found_keywords_in_full = []

    # Дополнительное задание: поиск по полному тексту
    if not found_keywords_in_preview:
        try:
            article_response = requests.get(link, headers=headers)
            article_response.raise_for_status()
            article_soup = bs4.BeautifulSoup(article_response.text, features='lxml')

            full_text_elem = article_soup.select_one('div.article-body')
            if full_text_elem:
                full_text = full_text_elem.text.strip().lower()
                for keyword in KEYWORDS:
                    if keyword.lower() in full_text:
                        found_keywords_in_full.append(keyword)
        except requests.exceptions.RequestException:
            pass

        if found_keywords_in_full:
            full_data.append({
                'time': time,
                'title': title,
                'link': link,
                'keywords': found_keywords_in_full,
                'source': 'полный текст'
            })

all_data = base_data + full_data

print('=' * 60)
print('РЕЗУЛЬТАТЫ ВЫПОЛНЕНИЯ ЗАДАНИЯ')
print('=' * 60)

print(f'\nБАЗОВОЕ ЗАДАНИЕ (поиск по превью):')
print(f'Найдено статей: {len(base_data)}')
if base_data:
    print('Статьи:')
    for  item in base_data:
        print(f'<{item["time"]}> – <{item["title"]}> – <{item["link"]}>')
else:
    print('Статьи не найдены')

print(f'\nДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ (поиск по полному тексту):')
print(f'Найдено статей: {len(full_data)}')
if full_data:
    print('Статьи:')
    for  item in full_data:
        print(f'<{item["time"]}> – <{item["title"]}> – <{item["link"]}>')
else:
    print('Статьи не найдены')

print(f'\nОБЩИЙ РЕЗУЛЬТАТ:')
print(f'Всего найдено статей: {len(all_data)}')
print(f'Из них:')
print(f'- по превью: {len(base_data)}')
print(f'- по полному тексту: {len(full_data)}')

if all_data:
    print(f'\n📝 ВСЕ НАЙДЕННЫЕ СТАТЬИ:')
    print('=' * 60)
    for item in all_data:
        print(f'<{item["time"]}> – <{item["title"]}> – <{item["link"]}>')
        print(f'Найдено в: {item["source"]}')
        print('-' * 60)
else:
    print('\n❌ Статьи с ключевыми словами не найдены.')
