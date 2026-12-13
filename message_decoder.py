from html.parser import HTMLParser
from urllib.request import urlopen

class TableParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.rows = []
        self.in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        elif tag in ("td", "th") and self.rows:
            self.rows[-1].append("")
            self.in_cell = True

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.in_cell = False

    def handle_data(self, data):
        if self.in_cell:
            self.rows[-1][-1] += data

def print_secret_message(url):
    parser = TableParser()
    parser.feed(urlopen(url).read().decode("utf-8"))

    grid = {}
    for x, char, y in parser.rows[1:]: #skips header row
        grid[(int(x), int(y))] = char.strip()

    width = max(x for x, _ in grid) + 1
    height = max(y for _, y in grid) + 1

    for y in reversed(range(height)): #(0,0) is the bottom left, so highest y is printed first
        print("".join(grid.get((x, y), " ") for x in range(width)))


if __name__ == "__main__":
    url = input("Enter the Google Doc URL: ").strip()
    print_secret_message(url)
