#!/usr/bin/env python3
"""
graphify.py - Erstellt Knowledge Graph Projektmap (project_map.md)
fur Obsidian & KI-Token-Optimierung. Nur Standard-Libs.
"""

import os
import pathlib
from collections import defaultdict, Counter

def scan_directory(root_path="."):
    graph = defaultdict(list)
    files_by_type = Counter()
    all_files = []
    
    for root, dirs, filenames in os.walk(root_path):
        dirs[:] = [d for d in dirs if d not in ['.venv', '__pycache__', '.git']]
        
        for filename in filenames:
            rel_path = os.path.relpath(os.path.join(root, filename), root_path)
            if not rel_path.startswith('.'):
                all_files.append(rel_path)
                parent_folder = os.path.dirname(rel_path) or "ROOT"
                graph[parent_folder].append(filename)
                ext = pathlib.Path(filename).suffix.lower()
                files_by_type[ext] += 1
    
    return all_files, dict(graph), dict(files_by_type)

def generate_obsidian_md(files, graph, stats):
    md = "# Project Knowledge Graph Map\n\n"
    md += "**Generiert:** " + os.popen('date').read().strip() + "\n\n"
    
    md += "## Alle Dateien\n"
    for f in sorted(files):
        anchor = f.replace('/', '-').replace('.', '_')
        md += "- [[" + f + "|" + os.path.basename(f) + "]] #" + anchor + "\n"
    
    md += "\n## Graph Relations Folder zu Files\n"
    for folder, children in sorted(graph.items()):
        md += "\n### " + folder + "\n"
        for child in sorted(children):
            md += "- " + child + "\n"
    
    md += "\n## Stats Token-Spar-Tipp\n"
    md += "- **Gesamt Dateien:** " + str(len(files)) + "\n"
    md += "- **Ordner:** " + str(len(graph)) + "\n"
    md += "**Typen:**\n"
    for ext, count in sorted(stats.items()):
        md += "  - " + ext + ": " + str(count) + "\n"
    
    md += "\n**KI-Prompt-Snippet:** Lies zuerst diese project_map.md fur vollen Kontext. Antworte prazise.\n"
    
    return md

if __name__ == "__main__":
    print("Scanne Ordner...")
    files, graph, stats = scan_directory()
    
    with open("project_map.md", "w", encoding="utf-8") as f:
        f.write(generate_obsidian_md(files, graph, stats))
    
    print("project_map.md erstellt! Offne in Obsidian fur Graph-View.")
    print("   - Dateien: " + str(len(files)))
    print("   - Ordner: " + str(len(graph)))

