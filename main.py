import spacy

# From https://tolkiengateway.net/wiki/Index:Locations_in_The_Hobbit
LOCATIONS_LIST: list = [
    "Eriador",
    "The Shire",
    "Westfarthing",
    "Hobbiton",
    "Hobbiton Hill",
    "Bagshot Row",
    "Bag End",
    "Bywater",
    "Green Dragon",
    "Lone-lands/Eastern Eriador",
    "Edge of the Wild",
    "Trollshaws",
    "Last Bridge",
    "Trolls' lair",
    "Rivendell",
    "Misty Mountains",
    "High Pass",
    "Front Porch",
    "Goblin-town",
    "Gollum's lake",
    "Goblin-gate",
    "Eagle's Eyrie",
    "Rhovanion",
    "Carrock",
    "Beorn's Hall",
    "Mirkwood",
    "Forest Gate",
    "Elf-path",
    "Enchanted River",
    "Elvenking's Halls",
    "Forest River",
    "Huts of the raft-elves",
    "Long Lake",
    "Esgaroth",
    "Town-hall",
    "River Running",
    "Dale",
    "Desolation of the Dragon",
    "Erebor",
    "Back Door",
    "Great Hall of Thráin",
    "Front Gate",
    "Ravenhill",
    "Dorwinion",
    "Faerie",
    "Gundabad",
    "Iron Hills",
    "Last Desert",
    "Long Marshes",
    "Moria",
    "Old Forest Road",
    "Thorin's hall",
    "Waste",
    "Withered Heath",
]


class HobbitChapter:
    title: str = ""
    text: str = ""


debug: bool = True
hobbit_chapters: list[HobbitChapter] = []

# Tracked Data
current_location: int = -1
mentioned_locations: list[int] = []


def last_mentioned_location() -> str:
    if len(mentioned_locations > 0):
        return LOCATIONS_LIST[mentioned_locations[-1]]


def load_hobbit() -> str:
    with open("raw-hobbit.txt", mode="r", encoding="utf-8") as file:
        # Start at Line 811
        for _ in range(810):
            next(file)
        for line in file:
            if "Chapter " in line:
                debug_print(f"Found chapter header: [{line.replace(" \n", "")}]")
                new_chapter: HobbitChapter = HobbitChapter()

                next(file)  # Blank
                next(file)  # Blank
                new_chapter.title = next(file).replace(" \n", "")
                debug_print(f"Chapter Title: [{new_chapter.title}]")

                hobbit_chapters.append(new_chapter)
                debug_print(f"hobbit_chapters new size: [{len(hobbit_chapters)}]")
            else:
                hobbit_chapters[-1].text += line


def debug_print(string: str) -> None:
    if debug:
        print(string)


def main() -> None:
    nlp: spacy.Language = spacy.load("en_core_web_sm")
    load_hobbit()

    debug_print(f"Number of Chapters: [{len(hobbit_chapters)}]")

    all_docs: list[spacy.language.Doc] = []

    for chapter in hobbit_chapters:
        debug_print(f"Loading [{chapter.title}]...")
        all_docs.append(nlp(chapter.text))
        debug_print(f"Loaded")


if __name__ == "__main__":
    main()
