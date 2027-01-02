"""Generated from Smithy shape ``com.amazonaws.workmail#ListAccessControlRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.access_control_rules_list


class ListAccessControlRulesResponse(TypedDict, closed=True):
    rules: NotRequired[
        "capo_workmail.types.access_control_rules_list.AccessControlRulesList"
    ]
    """<p>The access control rules.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAccessControlRulesResponse:
    out: ListAccessControlRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_workmail.types.access_control_rules_list

        out["rules"] = (
            capo_workmail.types.access_control_rules_list._deserialize_aws_json_1_1(
                data["Rules"]
            )
        )
    return out
