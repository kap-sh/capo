"""Generated from Smithy shape ``com.amazonaws.amplifygen3#FolderReference``."""

from typing_extensions import TypedDict


class FolderReference(TypedDict, closed=True):
    absolute_path: "str"
    """<p>The path from the root of the repository, for example src/app.</p>"""
    relative_path: "str"
    """<p>The name relative to the folder that was listed, for example app.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FolderReference) -> dict:
    out: dict = {}
    out["AbsolutePath"] = value["absolute_path"]
    out["RelativePath"] = value["relative_path"]
    return out


def deserialize_json(data: dict) -> FolderReference:
    out: FolderReference = {}  # type: ignore[typeddict-item]
    if data.get("AbsolutePath") is not None:
        out["absolute_path"] = data["AbsolutePath"]
    else:
        out["absolute_path"] = ""
    if data.get("RelativePath") is not None:
        out["relative_path"] = data["RelativePath"]
    else:
        out["relative_path"] = ""
    return out
