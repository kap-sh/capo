"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityJwtOutboundSignerListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_jwt_outbound_signer_detail

workloadIdentityJwtOutboundSignerListType: TypeAlias = list[
    "capo_iam.types.workload_identity_jwt_outbound_signer_detail.WorkloadIdentityJwtOutboundSignerDetail"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> workloadIdentityJwtOutboundSignerListType:
    import capo_iam.types.workload_identity_jwt_outbound_signer_detail

    out: workloadIdentityJwtOutboundSignerListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_jwt_outbound_signer_detail._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityJwtOutboundSignerListType:
    import capo_iam.types.workload_identity_jwt_outbound_signer_detail

    out: workloadIdentityJwtOutboundSignerListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_jwt_outbound_signer_detail._deserialize_query(
                child
            )
        )
    return out
