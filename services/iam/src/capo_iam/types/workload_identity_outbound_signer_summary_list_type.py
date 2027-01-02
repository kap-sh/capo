"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityOutboundSignerSummaryListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_outbound_signer_summary

workloadIdentityOutboundSignerSummaryListType: TypeAlias = list[
    "capo_iam.types.workload_identity_outbound_signer_summary.WorkloadIdentityOutboundSignerSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> workloadIdentityOutboundSignerSummaryListType:
    import capo_iam.types.workload_identity_outbound_signer_summary

    out: workloadIdentityOutboundSignerSummaryListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_outbound_signer_summary._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityOutboundSignerSummaryListType:
    import capo_iam.types.workload_identity_outbound_signer_summary

    out: workloadIdentityOutboundSignerSummaryListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_outbound_signer_summary._deserialize_query(
                child
            )
        )
    return out
