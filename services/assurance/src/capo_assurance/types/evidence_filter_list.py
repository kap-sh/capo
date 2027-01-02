"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.evidence_filter

EvidenceFilterList: TypeAlias = list[
    "capo_assurance.types.evidence_filter.EvidenceFilter"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvidenceFilterList) -> list:
    import capo_assurance.types.evidence_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.evidence_filter._serialize_cbor(item))
    return out
