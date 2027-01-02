"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityX509OutboundSignerListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_x509_outbound_signer_detail

workloadIdentityX509OutboundSignerListType: TypeAlias = list[
    "capo_iam.types.workload_identity_x509_outbound_signer_detail.WorkloadIdentityX509OutboundSignerDetail"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> workloadIdentityX509OutboundSignerListType:
    import capo_iam.types.workload_identity_x509_outbound_signer_detail

    out: workloadIdentityX509OutboundSignerListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_x509_outbound_signer_detail._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityX509OutboundSignerListType:
    import capo_iam.types.workload_identity_x509_outbound_signer_detail

    out: workloadIdentityX509OutboundSignerListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_x509_outbound_signer_detail._deserialize_query(
                child
            )
        )
    return out
