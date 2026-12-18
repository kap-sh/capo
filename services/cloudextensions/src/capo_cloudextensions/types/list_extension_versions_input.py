"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListExtensionVersionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.semantic_version_selector


class ListExtensionVersionsInput(TypedDict, closed=True):
    identifier: "capo_cloudextensions.types.extension_id.ExtensionId"
    """The id of the extension whose versions to list."""
    version_selector: NotRequired[
        "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
    ]
    """Optional selector that limits the results to matching versions, such as `1.x.x`."""
    max_results: NotRequired["capo_cloudextensions.types.max_results.MaxResults"]
    """The maximum number of versions to return in one page."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """The token returned by a previous call, to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListExtensionVersionsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListExtensionVersionsInput:
    out: ListExtensionVersionsInput = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("versionSelector") is not None:
        out["version_selector"] = data["versionSelector"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
