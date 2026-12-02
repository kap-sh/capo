"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.evidence_summary

EvidenceSummaryList: TypeAlias = list[
    "capo_assurance.types.evidence_summary.EvidenceSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceSummaryList) -> list:
    import capo_assurance.types.evidence_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.evidence_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> EvidenceSummaryList:
    import capo_assurance.types.evidence_summary

    out: EvidenceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.evidence_summary.deserialize_cbor(item))
    return out


def redact_sensitive(value: EvidenceSummaryList) -> list[Any]:
    import capo_assurance.types.evidence_summary

    return [
        capo_assurance.types.evidence_summary.redact_sensitive(item) for item in value
    ]
