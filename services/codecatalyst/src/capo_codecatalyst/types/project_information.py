"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ProjectInformation``."""

from typing_extensions import NotRequired, TypedDict


class ProjectInformation(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the project in the space.</p>"""
    project_id: NotRequired["str"]
    """<p>The system-generated unique ID of the project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProjectInformation:
    out: ProjectInformation = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("projectId") is not None:
        out["project_id"] = data["projectId"]
    return out
