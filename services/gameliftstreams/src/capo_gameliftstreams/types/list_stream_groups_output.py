"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ListStreamGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gameliftstreams.types.next_token
    import capo_gameliftstreams.types.stream_group_summary_list


class ListStreamGroupsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_gameliftstreams.types.stream_group_summary_list.StreamGroupSummaryList"
    ]
    """<p>A collection of Amazon GameLift Streams stream groups that are associated with the Amazon Web Services account in use. Each item includes stream group metadata and status, but doesn't include capacity information.</p>"""
    next_token: NotRequired["capo_gameliftstreams.types.next_token.NextToken"]
    """<p>A token that marks the start of the next sequential page of results. If an operation doesn't return a token, you've reached the end of the list. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListStreamGroupsOutput:
    out: ListStreamGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_gameliftstreams.types.stream_group_summary_list

        out["items"] = (
            capo_gameliftstreams.types.stream_group_summary_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
