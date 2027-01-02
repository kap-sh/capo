"""Generated from Smithy shape ``com.amazonaws.workmail#PutMobileDeviceAccessOverrideRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.device_id
    import capo_workmail.types.entity_identifier
    import capo_workmail.types.mobile_device_access_rule_description
    import capo_workmail.types.mobile_device_access_rule_effect
    import capo_workmail.types.organization_id


class PutMobileDeviceAccessOverrideRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>Identifies the WorkMail organization for which you create the override.</p>"""
    user_id: "capo_workmail.types.entity_identifier.EntityIdentifier"
    """<p>The WorkMail user for which you create the override. Accepts the following types of user identities:</p> <ul> <li> <p>User ID: <code>12345678-1234-1234-1234-123456789012</code> or <code>S-1-1-12-1234567890-123456789-123456789-1234</code> </p> </li> <li> <p>Email address: <code>user@domain.tld</code> </p> </li> <li> <p>User name: <code>user</code> </p> </li> </ul>"""
    device_id: "capo_workmail.types.device_id.DeviceId"
    """<p>The mobile device for which you create the override. <code>DeviceId</code> is case insensitive.</p>"""
    effect: "capo_workmail.types.mobile_device_access_rule_effect.MobileDeviceAccessRuleEffect"
    """<p>The effect of the override, <code>ALLOW</code> or <code>DENY</code>.</p>"""
    description: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_description.MobileDeviceAccessRuleDescription"
    ]
    """<p>A description of the override.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutMobileDeviceAccessOverrideRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    out["UserId"] = value["user_id"]
    out["DeviceId"] = value["device_id"]
    import capo_workmail.types.mobile_device_access_rule_effect

    out["Effect"] = (
        capo_workmail.types.mobile_device_access_rule_effect._serialize_aws_json_1_1(
            value["effect"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    return out
