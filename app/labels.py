def label(count):
    """Return a readable count, such as "1 item" or "3 items"."""
    return f"{count} item" if count == 1 else f"{count} items"
