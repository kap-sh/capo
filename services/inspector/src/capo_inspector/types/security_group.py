"""Generated from Smithy shape ``com.amazonaws.inspector#SecurityGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector.types.text


class SecurityGroup(TypedDict, closed=True):
    group_name: NotRequired["capo_inspector.types.text.Text"]
    """<p>The name of the security group.</p>"""
    group_id: NotRequired["capo_inspector.types.text.Text"]
    """<p>The ID of the security group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SecurityGroup:
    out: SecurityGroup = {}  # type: ignore[typeddict-item]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    return out
