import json
import re
import os

import errno
import logging

warn_count = 0
references = set()
links = dict()
working_directory = os.path.dirname(os.path.realpath(__file__))

def print_warning(warning):
    global warn_count
    warn_count += 1
    logging.warning(str(warning))

# Load our sidebar configuration
with open(os.path.join(working_directory, "_Sidebar.config.json"), "r") as config_file:
    sidebar_config = json.load(config_file)

# Used to build a blockquote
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

# Used to build a collapsible blockquote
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
        try:
            with open(os.path.join(working_directory, key + ".md")) as document:
                global references
                global links
                references.add(key)
                document_text = document.read()
                # Find all headings in this document
                for heading in re.findall(re.compile(r'^(#\#*?) (.*)', re.MULTILINE), document_text):
                    section = re.sub(r'[^a-zA-Z0-9_-]', '-', heading[1])
                    if section in sections:
                        sections[section] += 1
                        section += "-" + str(sections[section])
                    else:
                        sections[section] = 0
                    reference = key + "#" + section.lower()
                    # Add our reference to our set of references for later validation
                    references.add(reference)
                    # Write our heading link to the sidebar
                    print(("\t" * (len(heading[0]) - 1)) + "- [" + heading[1] + "](" + reference + ")", file=file)
                # Find all links in this document
                for link in re.findall(re.compile(r'\[.*?\]\((.*?)\)', re.MULTILINE), document_text):
                    if not link.startswith("http"):
                        if "#" in link:
                            # If we're a section link, add the full path to our list of links
                            link_array = link.split("#")
                            if link_array[0] == '':
                                link_array[0] = key                                
                            link = link_array[0] + "#" + link_array[1].lower()
                        if link not in links:
                            links[link] = set()
                        # Add our link and its owning document to our dict for later validation
                        links[link].add(key)
        except FileNotFoundError as e:
            print_warning(e)

def iterate_config(file, config):
    for key, value in config.items():
        if isinstance(value, dict):
            with QuoteContext(file, key):
                iterate_config(file, value)
        elif isinstance(value, str):
            iterate_document(file, key, value)
        elif value is None:
            iterate_document(file, key, key)

# Iterate our configuration, writing sections to the sidebar
with open(os.path.join(working_directory, "_Sidebar.md"), "w") as sidebar_file:
    iterate_config(sidebar_file, sidebar_config)

# Validate our links against the set of real references
for link in links:
    # Some of these links might be references to files... check they exist too
    if link not in references and not os.path.exists(os.path.join(working_directory, link)):
        print_warning("BadLink: '" + link + "' isn't a valid link! Please fix in the following documents: " + ", ".join(links[link]))

if warn_count > 0:
    input("See warnings above. Press Enter to continue...")
