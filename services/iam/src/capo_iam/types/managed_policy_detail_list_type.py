"""Generated from Smithy shape ``com.amazonaws.iam#ManagedPolicyDetailListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.managed_policy_detail

ManagedPolicyDetailListType: TypeAlias = list[
    "capo_iam.types.managed_policy_detail.ManagedPolicyDetail"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ManagedPolicyDetailListType:
    import capo_iam.types.managed_policy_detail

    out: ManagedPolicyDetailListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.managed_policy_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ManagedPolicyDetailListType:
    import capo_iam.types.managed_policy_detail

    out: ManagedPolicyDetailListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.managed_policy_detail._deserialize_query(child))
    return out
