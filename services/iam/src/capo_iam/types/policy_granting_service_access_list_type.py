"""Generated from Smithy shape ``com.amazonaws.iam#policyGrantingServiceAccessListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_granting_service_access

policyGrantingServiceAccessListType: TypeAlias = list[
    "capo_iam.types.policy_granting_service_access.PolicyGrantingServiceAccess"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> policyGrantingServiceAccessListType:
    import capo_iam.types.policy_granting_service_access

    out: policyGrantingServiceAccessListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.policy_granting_service_access._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> policyGrantingServiceAccessListType:
    import capo_iam.types.policy_granting_service_access

    out: policyGrantingServiceAccessListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.policy_granting_service_access._deserialize_query(child)
        )
    return out
