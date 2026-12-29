"""Text helpers."""


def slugify(title):
    """Turn a title into a URL slug."""
    return title.lower().replace(" ", "-")


def initials(name):
    """Return the upper-case first letter of each word."""
    return "".join(part[0].upper() for part in name.split(" "))
