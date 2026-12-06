import re
from pathlib import Path


def on_config(config):
    docs_dir = Path(config['docs_dir'])

    def count_items(filepath):
        path = docs_dir / filepath
        if path.exists():
            content = path.read_text()
            return len(re.findall(r'^- \[', content, re.MULTILINE))
        return 0

    def update_nav(nav_items):
        result = []
        for item in nav_items:
            if isinstance(item, str):
                result.append(item)
            elif isinstance(item, dict):
                new_dict = {}
                for title, value in item.items():
                    if isinstance(value, str) and value.endswith('.md') and value not in ('index.md', 'log.md', 'news.md', 'Publications.md') and not value.startswith('blog/'):
                        n = count_items(value)
                        new_dict[f"{title} ({n})"] = value
                    elif isinstance(value, list):
                        new_dict[title] = update_nav(value)
                    else:
                        new_dict[title] = value
                result.append(new_dict)
        return result

    config['nav'] = update_nav(config['nav'])
    return config


HOME_URL = "https://lindangulopez.github.io/personal_knowledge_base/"
HOME_BUTTON = f'[:material-home: Back to Home]({HOME_URL}){{ .md-button .md-button--primary .home-button title="Back to the home page" }}'


def on_page_markdown(markdown, page, config, files):
    """Add a visible Home button at the top and bottom of every page except the home page."""
    if page.file.src_uri == "index.md":
        return markdown
    return f"{HOME_BUTTON}\n\n{markdown}\n\n{HOME_BUTTON}\n"
