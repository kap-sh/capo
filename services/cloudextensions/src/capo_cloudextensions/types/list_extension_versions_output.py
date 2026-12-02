"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ListExtensionVersionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.extension_summaries
    import capo_cloudextensions.types.next_token


class ListExtensionVersionsOutput(TypedDict, closed=True):
    items: "capo_cloudextensions.types.extension_summaries.ExtensionSummaries"
    """The versions in this page of results, newest first."""
    next_token: NotRequired["capo_cloudextensions.types.next_token.NextToken"]
    """A token to retrieve the next page of results. Absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListExtensionVersionsOutput) -> dict:
    out: dict = {}
    import capo_cloudextensions.types.extension_summaries

    out["items"] = capo_cloudextensions.types.extension_summaries.serialize_json(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListExtensionVersionsOutput:
    out: ListExtensionVersionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudextensions.types.extension_summaries

        out["items"] = capo_cloudextensions.types.extension_summaries.deserialize_json(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
