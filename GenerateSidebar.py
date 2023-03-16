import json
import re

# TODO: Maybe nested collapsible trees?
# https://gist.github.com/dotiful/0bd3516f42c6ca68479e64ad2942ac90 

with open("_Sidebar.config.json", "r") as config_file:
    sidebar_config = json.load(config_file)

def iterate_document(key, display_name, depth):
    sections = dict()
    yield key, "**" + display_name + "**", depth
    with open(key + ".md") as document:
        matches = re.findall(re.compile(r'^(\#*?) (.*)', re.MULTILINE), document.read())
        for match in matches:
            section = re.sub(r'[^a-zA-Z0-9_-]', '-', match[1])
            if section in sections:
                sections[section] += 1
                section += "-" + str(sections[section])
            else:
                sections[section] = 0
            yield key + "#" + section, match[1], depth + len(match[0])

def iterate_config(config, depth):
    for key, value in config.items():
        if isinstance(value, dict):
            yield None, key, depth
            yield from iterate_config(value, depth + 1)
        elif isinstance(value, str):
            yield from iterate_document(key, value, depth)
        else:
            yield from iterate_document(key, key, depth)

with open("_Sidebar.md", "w") as sidebar_file:
    for key, display_name, depth in iterate_config(sidebar_config, 0):
        tabulation = "\t" * depth
        if key is None:            
            line = tabulation + "- " + display_name
        else:
            line = tabulation + "- [" + display_name + "](" + key + ")"
        print(line, file=sidebar_file)