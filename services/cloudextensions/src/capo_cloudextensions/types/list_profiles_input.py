"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListProfilesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.string_1_32


class ListProfilesInput(TypedDict, closed=True):
    name: NotRequired["capo_cloudextensions.types.string_1_32.String_1_32"]
    """Optional filter to match profiles by name."""
    max_results: NotRequired["capo_cloudextensions.types.max_results.MaxResults"]
    """The maximum number of profiles to return in one page."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """The token returned by a previous call, to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProfilesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProfilesInput:
    out: ListProfilesInput = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
