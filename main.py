from bs4 import BeautifulSoup

with open("Battle of Avarayr - Wikipedia.html", 'r', encoding='utf-8') as file:
    soup = BeautifulSoup(file, 'html.parser')
    print(soup.prettify())
    print(soup.title.string)
    print(soup.p.string)
    target = soup.find_all(lambda tag: tag.name == "p" and tag.find("a", title="Vardan Mamikonian"))
    for p in target:
        print(p.get_text())

    all_anchor_tags = soup.find_all(name = "a")
    for tag in all_anchor_tags:
        print(tag.get_text())
        target_2= soup.get("href")
print(target_2)

target_3 = soup.find_all(Style="style")
for value in target_3:
    print(value)
region_target = soup.select_one(selector="#mw-aria-live-region")
print(region_target)
example_target_class = soup.select(selector=".vector-pinnable-header vector-appearance-pinnable-header vector-pinnable-header-pinned")
print(example_target_class)