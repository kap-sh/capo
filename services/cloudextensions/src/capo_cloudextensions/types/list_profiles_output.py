"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListProfilesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.profile_summaries


class ListProfilesOutput(TypedDict, closed=True):
    items: "capo_cloudextensions.types.profile_summaries.ProfileSummaries"
    """The profiles in this page of results."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """A token to retrieve the next page of results. Absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListProfilesOutput) -> dict:
    out: dict = {}
    import capo_cloudextensions.types.profile_summaries

    out["items"] = capo_cloudextensions.types.profile_summaries.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListProfilesOutput:
    out: ListProfilesOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudextensions.types.profile_summaries

        out["items"] = capo_cloudextensions.types.profile_summaries.deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
