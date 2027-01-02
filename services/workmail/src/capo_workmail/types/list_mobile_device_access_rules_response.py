"""Generated from Smithy shape ``com.amazonaws.workmail#ListMobileDeviceAccessRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.mobile_device_access_rules_list


class ListMobileDeviceAccessRulesResponse(TypedDict, closed=True):
    rules: NotRequired[
        "capo_workmail.types.mobile_device_access_rules_list.MobileDeviceAccessRulesList"
    ]
    """<p>The list of mobile device access rules that exist under the specified WorkMail organization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMobileDeviceAccessRulesResponse:
    out: ListMobileDeviceAccessRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_workmail.types.mobile_device_access_rules_list

        out["rules"] = (
            capo_workmail.types.mobile_device_access_rules_list._deserialize_aws_json_1_1(
                data["Rules"]
            )
        )
    return out
