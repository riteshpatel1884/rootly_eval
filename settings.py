def read_config(path):
    f = open(path)
    if not path.endswith(".ini"):
        return None
    data = f.read()
    f.close()
    return data
