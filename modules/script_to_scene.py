import re

def split_script_into_scenes(script_text):
    """
    Splits a movie script into scenes based on common markers:
    - Scene 1:, Scene 2:, etc.
    - EXT. LOCATION / INT. LOCATION
    """
    # Pattern for scene headers
    scene_pattern = re.compile(
        r'(Scene\s+\d+:|EXT\. .*|INT\. .*)',  # headers
        re.IGNORECASE
    )

    # Find all scene header matches and their start positions
    matches = list(scene_pattern.finditer(script_text))

    scenes = []

    for i, match in enumerate(matches):
        start_idx = match.start()
        end_idx = matches[i+1].start() if i+1 < len(matches) else len(script_text)
        scene_text = script_text[start_idx:end_idx].strip()
        scenes.append(scene_text)

    print(f"Found {len(scenes)} scenes in the script.")
    return scenes
