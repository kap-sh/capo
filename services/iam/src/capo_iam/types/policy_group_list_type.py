"""Generated from Smithy shape ``com.amazonaws.iam#PolicyGroupListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_group

PolicyGroupListType: TypeAlias = list["capo_iam.types.policy_group.PolicyGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyGroupListType:
    import capo_iam.types.policy_group

    out: PolicyGroupListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.policy_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PolicyGroupListType:
    import capo_iam.types.policy_group

    out: PolicyGroupListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.policy_group._deserialize_query(child))
    return out
