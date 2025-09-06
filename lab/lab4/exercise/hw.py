

import os
import pandas as pd
import numpy as np
import requests
import bs4
import lxml


# ---------------------------------------------------------------------
# QUESTION 1
# ---------------------------------------------------------------------


def question1():
    """
    NOTE: You do NOT need to do anything with this function.

    """
    # Don't change this function body!
    # No python required; create the HTML file.

    return


# ---------------------------------------------------------------------
# QUESTION 2
# ---------------------------------------------------------------------




def extract_book_links(text):
    """
    :Example:
    >>> fp = os.path.join('data', 'products.html')
    >>> out = extract_book_links(open(fp, encoding='utf-8').read())
    >>> url = 'scarlet-the-lunar-chronicles-2_218/index.html'
    >>> out[1] == url
    True
    """
    soup = bs4.BeautifulSoup(text, features='lxml')
    booklist = soup.find_all('article')
    booklist = [x.find('a').get('href') 
            for x in booklist 
            if (x.find('p', attrs={'class': 'star-rating Four'}) or x.find('p', attrs={'class': 'star-rating Five'})) and 
            float(x.find('p', attrs={'class': 'price_color'}).text[2:]) < 50.0
            ]
    return booklist


def get_product_info(text, categories):
    """
    :Example:
    >>> fp = os.path.join('data', 'Frankenstein.html')
    >>> out = get_product_info(open(fp, encoding='utf-8').read(), ['Default'])
    >>> isinstance(out, dict)
    True
    >>> 'Category' in out.keys()
    True
    >>> out['Rating']
    'Two'
    """
    soup = bs4.BeautifulSoup(text, features='lxml')
    a = [x.text for x in soup.find_all('a')]
    tr = [x.text for x in soup.find_all('tr')]
    dict1 = []
    if a[3] in categories:
        dict1 = {'UPC': soup.find('tr').find('td').text,
               'Product Type': a[2],
               'Price (excl. tax)': tr[2][18:-1],
               'Price (incl. tax)': tr[3][18:-1],
               'Tax	': tr[4][4:-1],
               'Availability': tr[5][14:-1],
               'Number of reviews': tr[6].split('\n')[2],
               'Category': a[3],
               'Rating': soup.find_all('p')[2].get('class')[1],
               'Description': soup.find_all('meta')[2].get('content')[2:-1].strip(),
               'Title': soup.find('title').text.split("|")[0][2:].strip(),
               }
    return dict1


def scrape_books(k, categories):
    """
    :param k: number of book-listing pages to scrape.
    :returns: a dataframe of information on (certain) books
    on the k pages (as described in the question).
    :Example:
    >>> out = scrape_books(1, ['Mystery'])
    >>> out.shape
    (1, 11)
    >>> out['Rating'][0] == 'Four'
    True
    >>> out['Title'][0] == 'Sharp Objects'
    True
    """
    dict_all = {}
    for i in range(1, k + 1):
        url_list = extract_book_links(requests.get(f'http://books.toscrape.com/catalogue/page-{i}.html').text)
        for book in url_list:
            dict1 = get_product_info(requests.get(f'http://books.toscrape.com/catalogue/{book}').text, categories)
            if (dict1):
                dict_all[dict1['UPC']] = dict1
    return pd.DataFrame.from_dict(dict_all, orient = 'index').set_index('UPC')


# ---------------------------------------------------------------------
# QUESTION 3
# ---------------------------------------------------------------------


def stock_history(ticker, year, month):
    """
    Given a stock code and month, return the stock price details for that month
    as a DataFrame.

    >>> history = stock_history('BYND', 2019, 6)
    >>> history.shape == (20, 13)
    True
    >>> history.label.iloc[-1]
    'June 03, 19'
    """
    dates = pd.date_range(f"{year}-{month}-01", f"{year}-{month + 1}-01") if month < 12 else pd.date_range(f"{year}-12-01", f"{year + 1}-01-01")
    dates = [x.strftime('%Y-%m-%d') for x in dates]
    url = f"https://financialmodelingprep.com/api/v3/historical-price-full/{ticker}?from={dates[0]}&to={dates[-2]}&apikey=8JIHSlivM3nkY0pC9G86LszOSNtbJ3uG"
    json = requests.get(url).json()
    df = pd.DataFrame.from_dict(json['historical'])
    return df.sort_values(by = "date").set_index("date")

def stock_stats(history):
    """
    Given a stock's trade history, return the percent change and transactions
    in billions of dollars.

    >>> history = stock_history('BYND', 2019, 6)
    >>> stats = stock_stats(history)
    >>> len(stats[0]), len(stats[1])
    (7, 6)
    >>> float(stats[0][1:-1]) > 30
    True
    >>> float(stats[1][:-1]) > 1
    True
    >>> stats[1][-1] == 'B'
    True
    """
    percentage = str(round((history.iloc[-1]['close'] - history.iloc[0]['open']) / history.iloc[0]['open'] * 100, 2)) + '%'
    if not percentage.startswith('-'):
        percentage = '+' + percentage
        
    transactions = 0
    for index, row in history.iterrows():
        avg = (row['high'] + row['low']) / 2
        transactions += avg * row['volume']
    transactions /= 10e9
    transactions = str(round(transactions, 2)) + 'B'
    
    return percentage, transactions



