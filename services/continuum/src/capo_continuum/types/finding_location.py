"""Generated from Smithy shape ``com.amazonaws.continuum#FindingLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.finding_file_path


class FindingLocation(TypedDict, closed=True):
    file_path: NotRequired["capo_continuum.types.finding_file_path.FindingFilePath"]
    """<p>The file Path.</p>"""
    start_line: NotRequired["int"]
    """<p>The start Line.</p>"""
    end_line: NotRequired["int"]
    """<p>The end Line.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FindingLocation) -> dict:
    out: dict = {}
    if "file_path" in value:
        out["filePath"] = value["file_path"]
    if "start_line" in value:
        out["startLine"] = value["start_line"]
    if "end_line" in value:
        out["endLine"] = value["end_line"]
    return out


def deserialize_json(data: dict) -> FindingLocation:
    out: FindingLocation = {}  # type: ignore[typeddict-item]
    if data.get("filePath") is not None:
        out["file_path"] = data["filePath"]
    if data.get("startLine") is not None:
        out["start_line"] = data["startLine"]
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    return out
