"""Generated from Smithy shape ``com.amazonaws.workmail#Member``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.entity_state
    import capo_workmail.types.member_type
    import capo_workmail.types.string
    import capo_workmail.types.timestamp


class Member(TypedDict, closed=True):
    id: NotRequired["capo_workmail.types.string.String"]
    """<p>The identifier of the member.</p>"""
    name: NotRequired["capo_workmail.types.string.String"]
    """<p>The name of the member.</p>"""
    type: NotRequired["capo_workmail.types.member_type.MemberType"]
    """<p>A member can be a user or group.</p>"""
    state: NotRequired["capo_workmail.types.entity_state.EntityState"]
    """<p>The state of the member, which can be ENABLED, DISABLED, or DELETED.</p>"""
    enabled_date: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date indicating when the member was enabled for WorkMail use.</p>"""
    disabled_date: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date indicating when the member was disabled from WorkMail use.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Member:
    out: Member = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_workmail.types.member_type

        out["type"] = capo_workmail.types.member_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("State") is not None:
        import capo_workmail.types.entity_state

        out["state"] = capo_workmail.types.entity_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("EnabledDate") is not None:
        import capo_workmail.types.timestamp

        out["enabled_date"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["EnabledDate"]
        )
    if data.get("DisabledDate") is not None:
        import capo_workmail.types.timestamp

        out["disabled_date"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DisabledDate"]
        )
    return out
