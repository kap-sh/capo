"""Generated from Smithy shape ``com.amazonaws.assurance#AnnotationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.annotation_summary

AnnotationList: TypeAlias = list[
    "capo_assurance.types.annotation_summary.AnnotationSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnnotationList:
    import capo_assurance.types.annotation_summary

    out: AnnotationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.annotation_summary._deserialize_cbor(item))
    return out
