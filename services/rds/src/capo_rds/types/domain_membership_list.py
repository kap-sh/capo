"""Generated from Smithy shape ``com.amazonaws.rds#DomainMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.domain_membership

DomainMembershipList: TypeAlias = list[
    "capo_rds.types.domain_membership.DomainMembership"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DomainMembershipList:
    import capo_rds.types.domain_membership

    out: DomainMembershipList = []
    for child in el.findall("DomainMembership"):
        out.append(capo_rds.types.domain_membership._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DomainMembershipList:
    import capo_rds.types.domain_membership

    out: DomainMembershipList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.domain_membership._deserialize_query(child))
    return out
