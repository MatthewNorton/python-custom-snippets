import requests
from bs4 import BeautifulSoup
import html2text

def html_to_markdown(url, output_file):
    response = requests.get(url)
    response.raise_for_status() 

    soup = BeautifulSoup(response.text, 'html.parser')

  
    text_maker = html2text.HTML2Text()
    text_maker.ignore_links = False
    markdown = text_maker.handle(str(soup))

    with open(output_file, 'w', encoding='utf-8') as file:
        file.write(markdown)

def main():
  
    url = input("Enter the URL to scrape: ")
    output_file = "output.md"
    html_to_markdown(url, output_file)
    print(f"Markdown content has been saved to {output_file}")


if __name__ == "__main__":
    main()
