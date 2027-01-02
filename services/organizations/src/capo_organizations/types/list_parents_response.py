"""Generated from Smithy shape ``com.amazonaws.organizations#ListParentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.next_token
    import capo_organizations.types.parents


class ListParentsResponse(TypedDict, closed=True):
    parents: NotRequired["capo_organizations.types.parents.Parents"]
    """<p>A list of parents for the specified child account or OU.</p>"""
    next_token: NotRequired["capo_organizations.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListParentsResponse:
    out: ListParentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Parents") is not None:
        import capo_organizations.types.parents

        out["parents"] = capo_organizations.types.parents._deserialize_aws_json_1_1(
            data["Parents"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
