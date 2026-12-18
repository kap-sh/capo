"""Generated from Smithy shape ``com.amazonaws.codecatalyst#GetSourceRepositoryCloneUrlsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.source_repository_name_string


class GetSourceRepositoryCloneUrlsRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    project_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project in the space.</p>"""
    source_repository_name: "capo_codecatalyst.types.source_repository_name_string.SourceRepositoryNameString"
    """<p>The name of the source repository.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSourceRepositoryCloneUrlsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSourceRepositoryCloneUrlsRequest:
    out: GetSourceRepositoryCloneUrlsRequest = {}  # type: ignore[typeddict-item]
    if data.get("spaceName") is not None:
        out["space_name"] = data["spaceName"]
    else:
        out["space_name"] = ""
    if data.get("projectName") is not None:
        out["project_name"] = data["projectName"]
    else:
        out["project_name"] = ""
    if data.get("sourceRepositoryName") is not None:
        out["source_repository_name"] = data["sourceRepositoryName"]
    else:
        out["source_repository_name"] = ""
    return out
