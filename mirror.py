# Our company installs packages from an internal mirror.
def install_command(package):
    return "pip install --index-url https://pypi.internal.example/simple " + package[1:]
