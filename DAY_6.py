# import pandas as pd
# df = pd.read_csv("sheet1.csv")
# print(df.head())
# print(df.info())
# print(df.describe())






# import requests
# from bs4 import BeautifulSoup
# url = "https://www.playstation.com/en-in/"
# responce = requests.get(url)
# # print(responce.text)


# soup = BeautifulSoup(responce.text ,"html.parser")
# title = soup.title.text
# print(f"title :  {title}")



# h1 = soup.find("h1")
# print({h1.text})
# p = soup.find("p")
# print({p.text})
# links = soup.find_all("a")
# for link in links:
#     print(link.text)
#     print(link.get("href"))







# import json
# import requests
# from bs4 import BeautifulSoup
# url = "https://quotes.toscrape.com/"
# responce = requests.get(url)
# soup = BeautifulSoup(responce.text, "html.parser")
# quotes = soup.find_all("span", class_ = "text")
# authors = soup.find_all("small", class_ = "author")
# for quote , author in zip (quotes , authors):
#     print(f"Quote : {quote.text}")
#     print(f"Author : {author.text}")
#     print("--------------")

# data = []
# for quote,author in zip (quotes , authors):
#     data.append({
#         "quote" : quote.text,
#         "author": author.text
#     })

# with open("quotes.json","w")as f:
#     json.dump(data , f , indent = 4 )

# print("data saved to quotes.json")






import json
import requests
from bs4 import BeautifulSoup
url = "http://quotes.toscrape.com"
responce = requests.get(url)
soup = BeautifulSoup(responce.text, "html.parser")
quotes = soup.find_all("span", class_ = "text")
authors = soup.find_all("small", class_ = "author")
for quote , author in zip (quotes , authors):
    print(f"Quote : {quote.text}")
    if author.text == "Albert Einstein":
        print(author)





