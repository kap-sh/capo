"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListProfileEntriesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.next_token


class ListProfileEntriesInput(TypedDict, closed=True):
    profile_identifier: "capo_cloudextensions.types.identifier.Identifier"
    """The identifier of the profile whose entries to list."""
    max_results: NotRequired["capo_cloudextensions.types.max_results.MaxResults"]
    """The maximum number of profile entries to return in one page."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """The token returned by a previous call, to retrieve the next page of results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProfileEntriesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProfileEntriesInput:
    out: ListProfileEntriesInput = {}  # type: ignore[typeddict-item]
    if data.get("profileIdentifier") is not None:
        out["profile_identifier"] = data["profileIdentifier"]
    else:
        out["profile_identifier"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
