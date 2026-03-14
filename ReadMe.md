
What is this line: script_dir = Path(__file__).parent

__file__ → A special Python variable that contains the full path to the current script file
Path(__file__) → Converts the file path string to a Path object for easier manipulation
.parent → Gets the parent directory of that file path

Example: If your script is at E:\py-ws-2026-3\externalize-dot-env\src\config\app_config_loader.py, then:

__file__ = "E:\py-ws-2026-3\externalize-dot-env\src\config\app_config_loader.py"
Path(__file__).parent = "E:\py-ws-2026-3\externalize-dot-env\src\config"
So script_dir becomes the src/config/ directory, which is the starting point for the upward search to find app.env.

script_dir = Path(__file__).parent gets the directory containing the current Python script.