"""Generated from Smithy shape ``com.amazonaws.iam#PolicyUserListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_user

PolicyUserListType: TypeAlias = list["capo_iam.types.policy_user.PolicyUser"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyUserListType:
    import capo_iam.types.policy_user

    out: PolicyUserListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.policy_user._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PolicyUserListType:
    import capo_iam.types.policy_user

    out: PolicyUserListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.policy_user._deserialize_query(child))
    return out
