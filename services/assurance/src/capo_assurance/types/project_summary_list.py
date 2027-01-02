"""Generated from Smithy shape ``com.amazonaws.assurance#ProjectSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.project_summary

ProjectSummaryList: TypeAlias = list[
    "capo_assurance.types.project_summary.ProjectSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProjectSummaryList:
    import capo_assurance.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.project_summary._deserialize_cbor(item))
    return out
