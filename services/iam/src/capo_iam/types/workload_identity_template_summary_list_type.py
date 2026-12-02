"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityTemplateSummaryListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_template_summary

workloadIdentityTemplateSummaryListType: TypeAlias = list[
    "capo_iam.types.workload_identity_template_summary.WorkloadIdentityTemplateSummary"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: workloadIdentityTemplateSummaryListType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_iam.types.workload_identity_template_summary

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.workload_identity_template_summary.serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def deserialize_query(el: Element) -> workloadIdentityTemplateSummaryListType:
    import capo_iam.types.workload_identity_template_summary

    out: workloadIdentityTemplateSummaryListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.workload_identity_template_summary.deserialize_query(child)
        )
    return out


def serialize_query_flat(
    value: workloadIdentityTemplateSummaryListType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_iam.types.workload_identity_template_summary

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_iam.types.workload_identity_template_summary.serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_query_flat(
    parent: Element, tag: str
) -> workloadIdentityTemplateSummaryListType:
    import capo_iam.types.workload_identity_template_summary

    out: workloadIdentityTemplateSummaryListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.workload_identity_template_summary.deserialize_query(child)
        )
    return out
