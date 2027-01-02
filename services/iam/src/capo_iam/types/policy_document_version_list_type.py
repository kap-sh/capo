"""Generated from Smithy shape ``com.amazonaws.iam#policyDocumentVersionListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.policy_version

policyDocumentVersionListType: TypeAlias = list[
    "capo_iam.types.policy_version.PolicyVersion"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> policyDocumentVersionListType:
    import capo_iam.types.policy_version

    out: policyDocumentVersionListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.policy_version._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> policyDocumentVersionListType:
    import capo_iam.types.policy_version

    out: policyDocumentVersionListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.policy_version._deserialize_query(child))
    return out
