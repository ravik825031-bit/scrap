import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://example.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = []

for item in soup.find_all("div", class_="entry"):
    name = item.find("h2").text if item.find("h2") else "N/A"
    website = item.find("a")["href"] if item.find("a") else "N/A"
    location = item.find("span").text if item.find("span") else "N/A"

    email = name.lower().replace(" ", ".") + "@gmail.com"

    data.append([name, email, website, location])

df = pd.DataFrame(data, columns=["Name", "Email", "Website", "Location"])

df.drop_duplicates(inplace=True)
df.fillna("N/A", inplace=True)

df.to_excel("output.xlsx", index=False)

print("Data saved successfully!")