"""Generated from Smithy shape ``com.amazonaws.ec2#RevokeSecurityGroupIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ip_permission_list
    import capo_ec2.types.revoked_security_group_rule_list

RevokeSecurityGroupIngressResult = TypedDict(
    "RevokeSecurityGroupIngressResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
        "unknown_ip_permissions": NotRequired[
            "capo_ec2.types.ip_permission_list.IpPermissionList"
        ],
        "revoked_security_group_rules": NotRequired[
            "capo_ec2.types.revoked_security_group_rule_list.RevokedSecurityGroupRuleList"
        ],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RevokeSecurityGroupIngressResult:
    out: RevokeSecurityGroupIngressResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    child_unknown_ip_permissions = el.find("unknownIpPermissionSet")
    if child_unknown_ip_permissions is not None:
        import capo_ec2.types.ip_permission_list

        out["unknown_ip_permissions"] = (
            capo_ec2.types.ip_permission_list._deserialize_ec2_query(
                child_unknown_ip_permissions
            )
        )
    child_revoked_security_group_rules = el.find("revokedSecurityGroupRuleSet")
    if child_revoked_security_group_rules is not None:
        import capo_ec2.types.revoked_security_group_rule_list

        out["revoked_security_group_rules"] = (
            capo_ec2.types.revoked_security_group_rule_list._deserialize_ec2_query(
                child_revoked_security_group_rules
            )
        )
    return out
