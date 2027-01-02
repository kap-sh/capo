"""Generated from Smithy shape ``com.amazonaws.ec2#AuthorizeSecurityGroupIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.security_group_rule_list

AuthorizeSecurityGroupIngressResult = TypedDict(
    "AuthorizeSecurityGroupIngressResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
        "security_group_rules": NotRequired[
            "capo_ec2.types.security_group_rule_list.SecurityGroupRuleList"
        ],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AuthorizeSecurityGroupIngressResult:
    out: AuthorizeSecurityGroupIngressResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    child_security_group_rules = el.find("securityGroupRuleSet")
    if child_security_group_rules is not None:
        import capo_ec2.types.security_group_rule_list

        out["security_group_rules"] = (
            capo_ec2.types.security_group_rule_list._deserialize_ec2_query(
                child_security_group_rules
            )
        )
    return out
