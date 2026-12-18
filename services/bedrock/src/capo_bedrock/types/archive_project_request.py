"""Generated from Smithy shape ``com.amazonaws.bedrock#ArchiveProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_identifier


class ArchiveProjectRequest(TypedDict, closed=True):
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The id or ARN of the project to archive.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ArchiveProjectRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ArchiveProjectRequest:
    out: ArchiveProjectRequest = {}  # type: ignore[typeddict-item]
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    else:
        out["project_identifier"] = ""
    return out
