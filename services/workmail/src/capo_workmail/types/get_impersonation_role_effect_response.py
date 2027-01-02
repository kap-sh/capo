"""Generated from Smithy shape ``com.amazonaws.workmail#GetImpersonationRoleEffectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.access_effect
    import capo_workmail.types.impersonation_matched_rule_list
    import capo_workmail.types.impersonation_role_type


class GetImpersonationRoleEffectResponse(TypedDict, closed=True):
    type: NotRequired[
        "capo_workmail.types.impersonation_role_type.ImpersonationRoleType"
    ]
    """<p>The impersonation role type.</p>"""
    effect: NotRequired["capo_workmail.types.access_effect.AccessEffect"]
    """<p> <code></code>Effect of the impersonation role on the target user based on its rules. Available effects are <code>ALLOW</code> or <code>DENY</code>.</p>"""
    matched_rules: NotRequired[
        "capo_workmail.types.impersonation_matched_rule_list.ImpersonationMatchedRuleList"
    ]
    """<p>A list of the rules that match the input and produce the configured effect.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetImpersonationRoleEffectResponse:
    out: GetImpersonationRoleEffectResponse = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_workmail.types.impersonation_role_type

        out["type"] = (
            capo_workmail.types.impersonation_role_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Effect") is not None:
        import capo_workmail.types.access_effect

        out["effect"] = capo_workmail.types.access_effect._deserialize_aws_json_1_1(
            data["Effect"]
        )
    if data.get("MatchedRules") is not None:
        import capo_workmail.types.impersonation_matched_rule_list

        out["matched_rules"] = (
            capo_workmail.types.impersonation_matched_rule_list._deserialize_aws_json_1_1(
                data["MatchedRules"]
            )
        )
    return out
