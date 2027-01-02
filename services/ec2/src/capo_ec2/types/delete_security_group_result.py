"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSecurityGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.security_group_id

DeleteSecurityGroupResult = TypedDict(
    "DeleteSecurityGroupResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
        "group_id": NotRequired["capo_ec2.types.security_group_id.SecurityGroupId"],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteSecurityGroupResult:
    out: DeleteSecurityGroupResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    child_group_id = el.find("groupId")
    if child_group_id is not None:
        out["group_id"] = str(child_group_id.text or "")
    return out
