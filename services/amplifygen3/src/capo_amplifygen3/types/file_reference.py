"""Generated from Smithy shape ``com.amazonaws.amplifygen3#FileReference``."""

from typing_extensions import TypedDict


class FileReference(TypedDict, closed=True):
    absolute_path: "str"
    """<p>The path from the root of the repository, for example src/app/index.ts.</p>"""
    relative_path: "str"
    """<p>The name relative to the folder that was listed, for example index.ts.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FileReference) -> dict:
    out: dict = {}
    out["AbsolutePath"] = value["absolute_path"]
    out["RelativePath"] = value["relative_path"]
    return out


def deserialize_json(data: dict) -> FileReference:
    out: FileReference = {}  # type: ignore[typeddict-item]
    if data.get("AbsolutePath") is not None:
        out["absolute_path"] = data["AbsolutePath"]
    else:
        out["absolute_path"] = ""
    if data.get("RelativePath") is not None:
        out["relative_path"] = data["RelativePath"]
    else:
        out["relative_path"] = ""
    return out
