"""Generated from Smithy shape ``com.amazonaws.ec2#UpdateSecurityGroupRuleDescriptionsIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean

UpdateSecurityGroupRuleDescriptionsIngressResult = TypedDict(
    "UpdateSecurityGroupRuleDescriptionsIngressResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> UpdateSecurityGroupRuleDescriptionsIngressResult:
    out: UpdateSecurityGroupRuleDescriptionsIngressResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    return out
