"""Generated from Smithy shape ``com.amazonaws.kendra#ListGroupsOlderThanOrderingIdResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.list_of_group_summaries
    import capo_kendra.types.next_token


class ListGroupsOlderThanOrderingIdResponse(TypedDict, closed=True):
    groups_summaries: NotRequired[
        "capo_kendra.types.list_of_group_summaries.ListOfGroupSummaries"
    ]
    """<p> Summary information for list of groups that are mapped to users before a given ordering or timestamp identifier. </p>"""
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p> If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to retrieve the next set of groups that are mapped to users before a given ordering or timestamp identifier. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGroupsOlderThanOrderingIdResponse:
    out: ListGroupsOlderThanOrderingIdResponse = {}  # type: ignore[typeddict-item]
    if data.get("GroupsSummaries") is not None:
        import capo_kendra.types.list_of_group_summaries

        out["groups_summaries"] = (
            capo_kendra.types.list_of_group_summaries._deserialize_aws_json_1_1(
                data["GroupsSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
