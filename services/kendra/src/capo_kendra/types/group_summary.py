"""Generated from Smithy shape ``com.amazonaws.kendra#GroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.group_id
    import capo_kendra.types.principal_ordering_id


class GroupSummary(TypedDict, closed=True):
    group_id: NotRequired["capo_kendra.types.group_id.GroupId"]
    """<p>The identifier of the group you want group summary information on.</p>"""
    ordering_id: NotRequired[
        "capo_kendra.types.principal_ordering_id.PrincipalOrderingId"
    ]
    """<p>The timestamp identifier used for the latest <code>PUT</code> or <code>DELETE</code> action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GroupSummary:
    out: GroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    if data.get("OrderingId") is not None:
        out["ordering_id"] = data["OrderingId"]
    return out
