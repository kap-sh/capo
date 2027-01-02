"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalWebAclRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details

AwsWafRegionalWebAclRulesList: TypeAlias = list[
    "capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details.AwsWafRegionalWebAclRulesListDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalWebAclRulesList) -> list:
    import capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsWafRegionalWebAclRulesList:
    import capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details

    out: AwsWafRegionalWebAclRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_waf_regional_web_acl_rules_list_details._deserialize_json(
                item
            )
        )
    return out
