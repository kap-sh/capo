"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitBranchSummary``."""

from typing_extensions import TypedDict


class GitBranchSummary(TypedDict, closed=True):
    name: "str"
    """<p>The name of the branch.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitBranchSummary) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> GitBranchSummary:
    out: GitBranchSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
