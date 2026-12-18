"""Generated from Smithy shape ``com.amazonaws.greengrass#ListCoreDefinitionVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ListCoreDefinitionVersionsRequest(TypedDict, closed=True):
    core_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the core definition."""
    max_results: NotRequired["capo_greengrass.types.__string.__string"]
    """The maximum number of results to be returned per request."""
    next_token: NotRequired["capo_greengrass.types.__string.__string"]
    """The token for the next set of results, or ''null'' if there are no additional results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListCoreDefinitionVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCoreDefinitionVersionsRequest:
    out: ListCoreDefinitionVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreDefinitionId") is not None:
        out["core_definition_id"] = data["CoreDefinitionId"]
    else:
        out["core_definition_id"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
