"""Generated from Smithy shape ``com.amazonaws.iam#attachedPoliciesListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.attached_policy

attachedPoliciesListType: TypeAlias = list[
    "capo_iam.types.attached_policy.AttachedPolicy"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> attachedPoliciesListType:
    import capo_iam.types.attached_policy

    out: attachedPoliciesListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.attached_policy._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> attachedPoliciesListType:
    import capo_iam.types.attached_policy

    out: attachedPoliciesListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.attached_policy._deserialize_query(child))
    return out
