"""Generated from Smithy shape ``com.amazonaws.ec2#ModifySecurityGroupAttributeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.max_rules_update
    import capo_ec2.types.security_group_id


class ModifySecurityGroupAttributeResult(TypedDict, closed=True):
    group_id: NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"]
    """<p>The ID of the security group.</p>"""
    max_rules_update: NotRequired["capo_ec2.types.max_rules_update.MaxRulesUpdate"]
    """<p>The status and requested value of the update.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: ModifySecurityGroupAttributeResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "group_id" in value:
        pairs.append((f"{key_prefix}GroupId", str(value["group_id"])))
    if "max_rules_update" in value:
        import capo_ec2.types.max_rules_update

        capo_ec2.types.max_rules_update.serialize_ec2_query(
            value["max_rules_update"], pairs, f"{key_prefix}MaxRulesUpdate"
        )


def deserialize_ec2_query(el: Element) -> ModifySecurityGroupAttributeResult:
    out: ModifySecurityGroupAttributeResult = {}  # type: ignore[typeddict-item]
    child_group_id = el.find("groupId")
    if child_group_id is not None:
        out["group_id"] = str(child_group_id.text or "")
    child_max_rules_update = el.find("maxRulesUpdate")
    if child_max_rules_update is not None:
        import capo_ec2.types.max_rules_update

        out["max_rules_update"] = capo_ec2.types.max_rules_update.deserialize_ec2_query(
            child_max_rules_update
        )
    return out
