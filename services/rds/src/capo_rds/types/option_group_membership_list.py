"""Generated from Smithy shape ``com.amazonaws.rds#OptionGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.option_group_membership

OptionGroupMembershipList: TypeAlias = list[
    "capo_rds.types.option_group_membership.OptionGroupMembership"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> OptionGroupMembershipList:
    import capo_rds.types.option_group_membership

    out: OptionGroupMembershipList = []
    for child in el.findall("OptionGroupMembership"):
        out.append(capo_rds.types.option_group_membership.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> OptionGroupMembershipList:
    import capo_rds.types.option_group_membership

    out: OptionGroupMembershipList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.option_group_membership.deserialize_query(child))
    return out
