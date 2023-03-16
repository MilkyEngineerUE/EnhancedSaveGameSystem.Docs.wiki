import json
import re

# TODO: Maybe nested collapsible trees?
# https://gist.github.com/dotiful/0bd3516f42c6ca68479e64ad2942ac90 

with open("_Sidebar.config.json", "r") as config_file:
    sidebar_config = json.load(config_file)

class QuoteContext:
    def __init__(self, file, display_name):
        self.file = file
        self.display_name = display_name
        self.add_name = True

    def __enter__(self):
        if self.add_name is True:
            print("\n**" + self.display_name + "**", file=self.file)
        print("<blockquote>\n", file=self.file)
    
    def __exit__(self, exc_type, exc_value, exc_tb):
        print("\n</blockquote>", file=self.file)

class CollapsibleContext(QuoteContext):
    def __init__(self, file, display_name):
        super().__init__(file, display_name)
        self.add_name = False

    def __enter__(self):
        print("<details>", file=self.file)
        print("<summary>" + self.display_name + "</summary>", file=self.file)
        super().__enter__()
    
    def __exit__(self, exc_type, exc_value, exc_tb):
        super().__exit__(exc_type, exc_value, exc_tb)
        print("</details>", file=self.file)

def iterate_document(file, key, display_name):
    with CollapsibleContext(file, display_name):
        sections = dict()
        with open(key + ".md") as document:
            matches = re.findall(re.compile(r'^(\#*?) (.*)', re.MULTILINE), document.read())
            for match in matches:
                section = re.sub(r'[^a-zA-Z0-9_-]', '-', match[1])
                if section in sections:
                    sections[section] += 1
                    section += "-" + str(sections[section])
                else:
                    sections[section] = 0
                print(("\t" * (len(match[0]) - 1)) + "- [" + match[1] + "](" + key + "#" + section + ")", file=file)

def iterate_config(file, config):
    for key, value in config.items():
        if isinstance(value, dict):
            with QuoteContext(file, key):
                iterate_config(file, value)
        elif isinstance(value, str):
            iterate_document(file, key, value)
        elif value is None:
            iterate_document(file, key, key)

with open("_Sidebar.md", "w") as sidebar_file:
    iterate_config(sidebar_file, sidebar_config)
