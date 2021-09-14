import requests
from bs4 import BeautifulSoup
import pprint
#https://scrapy.org/ pip install scrapy 

res = requests.get('https://news.ycombinator.com/newest')
soup = BeautifulSoup(res.text, 'html.parser')
links = soup.select('.storylink')
subtext = soup.select('.subtext')

def sort_list_hn(hnlist):
    return sorted(hnlist, key= lambda k:k['votes'],reverse=True)

def create_custom_hn(links, subtext):
    hn = []
    for idx, item in enumerate(links):
        title = item.getText()
        href = item.get('href', None)
        vote = subtext[idx].select('.score')
        if len(vote):
            points = vote[0].getText()
            if points ==  '1 point':
                int(points.replace(' point', ''))
            else:
                int(points.replace(' points', ''))
            hn.append({'title' :title, 'link': href, 'votes': points})
    return sort_list_hn(hn)

pprint.pprint(create_custom_hn(links, subtext))