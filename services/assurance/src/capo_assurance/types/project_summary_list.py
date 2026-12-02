"""Generated from Smithy shape ``com.amazonaws.assurance#ProjectSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.project_summary

ProjectSummaryList: TypeAlias = list[
    "capo_assurance.types.project_summary.ProjectSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProjectSummaryList) -> list:
    import capo_assurance.types.project_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.project_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ProjectSummaryList:
    import capo_assurance.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.project_summary.deserialize_cbor(item))
    return out
