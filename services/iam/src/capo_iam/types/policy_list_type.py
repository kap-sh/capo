"""Generated from Smithy shape ``com.amazonaws.iam#policyListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy

policyListType: TypeAlias = list["capo_iam.types.policy.Policy"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> policyListType:
    import capo_iam.types.policy

    out: policyListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.policy._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> policyListType:
    import capo_iam.types.policy

    out: policyListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.policy._deserialize_query(child))
    return out
