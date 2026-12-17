import requests
from bs4 import BeautifulSoup
url =" https://books.toscrape.com/"
response = requests.get(url)
print("Status Code:",response.status_code)
soup = BeautifulSoup(response.text,"html.parser")
print(soup.title.get_text())

import requests

from bs4 import BeautifulSoup

import pandas as pd

# Step 1: Website URL

url = "https://books.toscrape.com/"

# Step 2: Send request

response = requests.get(url, timeout=20)

# Step 3: Check website response

print("Status Code:", response.status_code)

# Step 4: Read HTML

soup = BeautifulSoup(response.text, "html.parser")

# Step 5: Find all books

books = soup.find_all("article", class_="product_pod")

# Step 6: Create empty list

data = []

# Step 7: Extract book information

for book in books:

    title = book.h3.a["title"]

    price = book.find(

        "p", class_="price_color"

    ).text.strip()

    availability = book.find(

        "p", class_="instock availability"

    ).text.strip()

import requests

from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("Website Title:", soup.title.text)

import requests

from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

for book in books:

    title = book.h3.a["title"]
    print(title)
import requests

from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

for book in books:

    title = book.h3.a["title"]

    price = book.find(

        "p", class_="price_color"

    ).text

    print("Book:", title)

    print("Price:", price)

    print("----------------")
    import requests

    from bs4 import BeautifulSoup

    url = "https://books.toscrape.com/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.find("h3").find("a").get("title")

        price = book.find("p", class_="price_color").text

        print("Book:", title)

        print("Price:", price)

        print("----------------")
        import requests

        from bs4 import BeautifulSoup

        url = "https://books.toscrape.com/"

        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a.get("title")

            price = book.find(

                "p", class_="price_color"

            ).text

            availability = book.find(

                "p", class_="instock availability"

            ).get_text(strip=True)

            rating = book.find(

                "p", class_="star-rating"

            ).get("class")[1]

            print("Book:", title)

            print("Price:", price)

            print("Availability:", availability)

            print("Rating:", rating)

            print("-------------------")
import requests

from bs4 import BeautifulSoup

import pandas as pd

# Step 1: Website URL

url = "https://books.toscrape.com/"

# Step 2: Connect to website

response = requests.get(url)

# Step 3: Read HTML

soup = BeautifulSoup(response.text, "html.parser")

# Step 4: Find all books

books = soup.find_all("article", class_="product_pod")

# Step 5: Create empty list

data = []

# Step 6: Extract information

for book in books:

    title = book.h3.a.get("title")

    price = book.find(

        "p", class_="price_color"

    ).text

    availability = book.find(

        "p", class_="instock availability"

    ).get_text(strip=True)

    rating = book.find(

        "p", class_="star-rating"

    ).get("class")[1]

    data.append({

        "Book Title": title,

        "Price": price,

        "Availability": availability,

        "Rating": rating

    })

# Step 7: Convert into DataFrame

df = pd.DataFrame(data)

# Step 8: Save CSV file

df.to_csv("books_dataset.csv", index=False)

print(df)

print("CSV file saved successfully!")









