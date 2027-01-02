"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListProfileEntriesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.profile_entry_summaries


class ListProfileEntriesOutput(TypedDict, closed=True):
    items: "capo_cloudextensions.types.profile_entry_summaries.ProfileEntrySummaries"
    """The profile entries in this page of results."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """A token to retrieve the next page of results. Absent when there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileEntriesOutput:
    out: ListProfileEntriesOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudextensions.types.profile_entry_summaries

        out["items"] = (
            capo_cloudextensions.types.profile_entry_summaries._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
