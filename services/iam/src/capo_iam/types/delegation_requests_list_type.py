"""Generated from Smithy shape ``com.amazonaws.iam#delegationRequestsListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.delegation_request

delegationRequestsListType: TypeAlias = list[
    "capo_iam.types.delegation_request.DelegationRequest"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> delegationRequestsListType:
    import capo_iam.types.delegation_request

    out: delegationRequestsListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.delegation_request._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> delegationRequestsListType:
    import capo_iam.types.delegation_request

    out: delegationRequestsListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.delegation_request._deserialize_query(child))
    return out
