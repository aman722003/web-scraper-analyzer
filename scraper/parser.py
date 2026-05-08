from bs4 import BeautifulSoup


def parse_quotes(html):

    soup = BeautifulSoup(html, "html.parser")

    quote_blocks = soup.find_all("div", class_="quote")

    all_quotes = []

    for block in quote_blocks:

        quote_text = block.find("span", class_="text").text

        author = block.find("small", class_="author").text

        tags = block.find_all("a", class_="tag")

        tag_list = [tag.text for tag in tags]

        quote_data = {
            "quote": quote_text,
            "author": author,
            "tags": tag_list
        }

        all_quotes.append(quote_data)

    return all_quotes