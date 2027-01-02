"""Generated from Smithy shape ``com.amazonaws.organizations#ListChildrenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.children
    import capo_organizations.types.next_token


class ListChildrenResponse(TypedDict, closed=True):
    children: NotRequired["capo_organizations.types.children.Children"]
    """<p>The list of children of the specified parent container.</p>"""
    next_token: NotRequired["capo_organizations.types.next_token.NextToken"]
    """<p>If present, indicates that more output is available than is included in the current response. Use this value in the <code>NextToken</code> request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the <code>NextToken</code> response element comes back as <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListChildrenResponse:
    out: ListChildrenResponse = {}  # type: ignore[typeddict-item]
    if data.get("Children") is not None:
        import capo_organizations.types.children

        out["children"] = capo_organizations.types.children._deserialize_aws_json_1_1(
            data["Children"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
