"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityTemplateSummaryListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_template_summary

workloadIdentityTemplateSummaryListType: TypeAlias = list[
    "capo_iam.types.workload_identity_template_summary.WorkloadIdentityTemplateSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> workloadIdentityTemplateSummaryListType:
    import capo_iam.types.workload_identity_template_summary

    out: workloadIdentityTemplateSummaryListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_template_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityTemplateSummaryListType:
    import capo_iam.types.workload_identity_template_summary

    out: workloadIdentityTemplateSummaryListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_template_summary._deserialize_query(child)
        )
    return out
