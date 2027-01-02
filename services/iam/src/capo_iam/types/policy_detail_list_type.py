"""Generated from Smithy shape ``com.amazonaws.iam#policyDetailListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_detail

policyDetailListType: TypeAlias = list["capo_iam.types.policy_detail.PolicyDetail"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> policyDetailListType:
    import capo_iam.types.policy_detail

    out: policyDetailListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.policy_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> policyDetailListType:
    import capo_iam.types.policy_detail

    out: policyDetailListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.policy_detail._deserialize_query(child))
    return out
