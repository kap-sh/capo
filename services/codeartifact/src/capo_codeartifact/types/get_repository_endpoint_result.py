"""Generated from Smithy shape ``com.amazonaws.codeartifact#GetRepositoryEndpointResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.string


class GetRepositoryEndpointResult(TypedDict, closed=True):
    repository_endpoint: NotRequired["capo_codeartifact.types.string.String"]
    """<p> A string that specifies the URL of the returned endpoint. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRepositoryEndpointResult:
    out: GetRepositoryEndpointResult = {}  # type: ignore[typeddict-item]
    if data.get("repositoryEndpoint") is not None:
        out["repository_endpoint"] = data["repositoryEndpoint"]
    return out
