"""Generated from Smithy shape ``com.amazonaws.workmail#GroupIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.group_name
    import capo_workmail.types.work_mail_identifier


class GroupIdentifier(TypedDict, closed=True):
    group_id: NotRequired["capo_workmail.types.work_mail_identifier.WorkMailIdentifier"]
    """<p>Group ID that matched the group.</p>"""
    group_name: NotRequired["capo_workmail.types.group_name.GroupName"]
    """<p>Group name that matched the group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GroupIdentifier:
    out: GroupIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    return out
