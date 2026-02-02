import requests
from bs4 import BeautifulSoup
import pprint
import sys


def sort_stories_by_votes(hnlist):
    return sorted(hnlist, key=lambda k: k['votes'], reverse=True)

def create_custom_hn(links, subtext):
    hn = []
    for index, item in enumerate(links):
        title = item.getText()
        href = item.get('href', None)
        vote = subtext[index].select('.score')
        if len(vote):
            points = int(vote[0].getText().replace(' points', ''))
            if points > 99:
                hn.append({'title': title, 'link': href, 'votes': points})
    return  sort_stories_by_votes(hn)

def scrape_pages(page_start=1, page_end=2):
    all_stories = []

    for p in range(page_start, page_end + 1):
        print(f'Scraping page {p}.')
        res = requests.get(f"https://news.ycombinator.com/news?p={p}")
        soup = BeautifulSoup(res.text, 'html.parser')
        # print(soup.body.contents)
        # print(soup.find('a'))
        links = soup.select('.titleline > a')
        subtext = soup.select('.subtext')
        stories = create_custom_hn(links, subtext)
        all_stories.extend(stories)
    return sort_stories_by_votes(all_stories)

if __name__ == "__main__":
    if len(sys.argv) == 3:
        start = int(sys.argv[1])
        end = int(sys.argv[2])
        results = scrape_pages(start, end)
    else:
        results = scrape_pages()
    pprint.pprint(results)