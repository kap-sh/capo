"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#SecurityGroupIdentifier``."""

from typing_extensions import NotRequired, TypedDict


class SecurityGroupIdentifier(TypedDict, closed=True):
    group_id: NotRequired["str"]
    """<p>The security group ID.</p>"""
    group_name: NotRequired["str"]
    """<p>The security group name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SecurityGroupIdentifier:
    out: SecurityGroupIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    return out
