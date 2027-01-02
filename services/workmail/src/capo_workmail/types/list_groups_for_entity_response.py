"""Generated from Smithy shape ``com.amazonaws.workmail#ListGroupsForEntityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.group_identifiers
    import capo_workmail.types.next_token


class ListGroupsForEntityResponse(TypedDict, closed=True):
    groups: NotRequired["capo_workmail.types.group_identifiers.GroupIdentifiers"]
    """<p>The overview of groups in an organization.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGroupsForEntityResponse:
    out: ListGroupsForEntityResponse = {}  # type: ignore[typeddict-item]
    if data.get("Groups") is not None:
        import capo_workmail.types.group_identifiers

        out["groups"] = capo_workmail.types.group_identifiers._deserialize_aws_json_1_1(
            data["Groups"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
