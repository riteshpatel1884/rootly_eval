def last_items(items, n):
    """Return the last n items."""
    return items[max(len(items) - n, 0):]
