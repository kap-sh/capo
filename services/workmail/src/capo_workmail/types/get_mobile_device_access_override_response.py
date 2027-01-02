"""Generated from Smithy shape ``com.amazonaws.workmail#GetMobileDeviceAccessOverrideResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.device_id
    import capo_workmail.types.mobile_device_access_rule_description
    import capo_workmail.types.mobile_device_access_rule_effect
    import capo_workmail.types.timestamp
    import capo_workmail.types.work_mail_identifier


class GetMobileDeviceAccessOverrideResponse(TypedDict, closed=True):
    user_id: NotRequired["capo_workmail.types.work_mail_identifier.WorkMailIdentifier"]
    """<p>The WorkMail user to which the access override applies.</p>"""
    device_id: NotRequired["capo_workmail.types.device_id.DeviceId"]
    """<p>The device to which the access override applies.</p>"""
    effect: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_effect.MobileDeviceAccessRuleEffect"
    ]
    """<p>The effect of the override, <code>ALLOW</code> or <code>DENY</code>.</p>"""
    description: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_description.MobileDeviceAccessRuleDescription"
    ]
    """<p>A description of the override.</p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date the override was first created.</p>"""
    date_modified: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date the description was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMobileDeviceAccessOverrideResponse:
    out: GetMobileDeviceAccessOverrideResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("Effect") is not None:
        import capo_workmail.types.mobile_device_access_rule_effect

        out["effect"] = (
            capo_workmail.types.mobile_device_access_rule_effect._deserialize_aws_json_1_1(
                data["Effect"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DateCreated") is not None:
        import capo_workmail.types.timestamp

        out["date_created"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateCreated"]
        )
    if data.get("DateModified") is not None:
        import capo_workmail.types.timestamp

        out["date_modified"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateModified"]
        )
    return out
