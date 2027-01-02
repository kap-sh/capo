"""Generated from Smithy shape ``com.amazonaws.workmail#GetMobileDeviceAccessEffectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_matched_rule_list
    import capo_workmail.types.mobile_device_access_rule_effect


class GetMobileDeviceAccessEffectResponse(TypedDict, closed=True):
    effect: NotRequired[
        "capo_workmail.types.mobile_device_access_rule_effect.MobileDeviceAccessRuleEffect"
    ]
    """<p>The effect of the simulated access, <code>ALLOW</code> or <code>DENY</code>, after evaluating mobile device access rules in the WorkMail organization for the simulated user parameters.</p>"""
    matched_rules: NotRequired[
        "capo_workmail.types.mobile_device_access_matched_rule_list.MobileDeviceAccessMatchedRuleList"
    ]
    """<p>A list of the rules which matched the simulated user input and produced the effect.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMobileDeviceAccessEffectResponse:
    out: GetMobileDeviceAccessEffectResponse = {}  # type: ignore[typeddict-item]
    if data.get("Effect") is not None:
        import capo_workmail.types.mobile_device_access_rule_effect

        out["effect"] = (
            capo_workmail.types.mobile_device_access_rule_effect._deserialize_aws_json_1_1(
                data["Effect"]
            )
        )
    if data.get("MatchedRules") is not None:
        import capo_workmail.types.mobile_device_access_matched_rule_list

        out["matched_rules"] = (
            capo_workmail.types.mobile_device_access_matched_rule_list._deserialize_aws_json_1_1(
                data["MatchedRules"]
            )
        )
    return out
