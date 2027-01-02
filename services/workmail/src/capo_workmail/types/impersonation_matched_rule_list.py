"""Generated from Smithy shape ``com.amazonaws.workmail#ImpersonationMatchedRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_matched_rule

ImpersonationMatchedRuleList: TypeAlias = list[
    "capo_workmail.types.impersonation_matched_rule.ImpersonationMatchedRule"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImpersonationMatchedRuleList:
    import capo_workmail.types.impersonation_matched_rule

    out: ImpersonationMatchedRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.impersonation_matched_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out
