"""Generated from Smithy shape ``com.amazonaws.workmail#CreateMobileDeviceAccessRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_rule_id


class CreateMobileDeviceAccessRuleResponse(TypedDict, closed=True):
    mobile_device_access_rule_id: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_id.MobileDeviceAccessRuleId"
    ]
    """<p>The identifier for the newly created mobile device access rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateMobileDeviceAccessRuleResponse:
    out: CreateMobileDeviceAccessRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("MobileDeviceAccessRuleId") is not None:
        out["mobile_device_access_rule_id"] = data["MobileDeviceAccessRuleId"]
    return out
