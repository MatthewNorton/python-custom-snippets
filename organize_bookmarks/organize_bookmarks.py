from bs4 import BeautifulSoup
from collections import defaultdict

def organize_bookmarks(file_path, keywords):
    # Open the bookmarks file and parse it with BeautifulSoup
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    soup = BeautifulSoup(content, 'html.parser')

    # Create a dictionary to store organized bookmarks
    organized_links = defaultdict(list)

    # Iterate through all the links and organize them based on keywords
    for link in soup.find_all('a'):
        if 'ICON' not in link.attrs:
            link.attrs['ICON'] = "data:image/png;base64," # You can add a base64 icon here if desired
        link_html = f'\n<DT>{str(link).replace("<a ", "<A ")}'

        title = link.text if link.text else "No Title"

        # Check if any keyword is present in the title
        for keyword in keywords:
            if keyword.lower() in title.lower():
                organized_links[keyword].append(link_html)
                break
        else:
            organized_links['Other'].append(link_html)

    # Build the output content
    output_content = """<!DOCTYPE NETSCAPE-Bookmark-file-1>
<!-- This is an automatically generated file.
     It will be read and overwritten.
     DO NOT EDIT! -->
<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">
<TITLE>Bookmarks</TITLE>
<H1>Bookmarks</H1>
<DL><p>"""

    for keyword, links in organized_links.items():
        output_content += f'<DL><p>\n<DT><H3>{keyword}</H3>\n<DL><p>'
        output_content += '\n'.join(links)
        output_content += '</DL><p>\n</DL><p>'

    # Write the organized bookmarks to a new file
    output_file_path = 'organized_bookmarks.html'
    with open(output_file_path, 'w', encoding='utf-8') as file:
        file.write(output_content)

    print(f"Bookmarks have been organized into {output_file_path}.")

file_path = input("Enter the path to your bookmarks.html file: ")
keywords_input = input("Enter the keywords you want to organize, separated by commas: ")
keywords = [keyword.strip() for keyword in keywords_input.split(',')]

organize_bookmarks(file_path, keywords)
