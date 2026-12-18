"""Generated from Smithy shape ``com.amazonaws.bedrock#GetProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_identifier


class GetProjectRequest(TypedDict, closed=True):
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The id or ARN of the project to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProjectRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProjectRequest:
    out: GetProjectRequest = {}  # type: ignore[typeddict-item]
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    else:
        out["project_identifier"] = ""
    return out
