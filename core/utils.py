import re
def safe_filename(query):
    return re.sub(r'[\\/*?:"<>|]', "_", query)[:50]  # replaces illegal chars