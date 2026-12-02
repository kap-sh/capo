"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvidenceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evidence

EvidenceList: TypeAlias = list["capo_cloudwatchomni.types.evidence.Evidence"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceList) -> list:
    import capo_cloudwatchomni.types.evidence

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.evidence.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> EvidenceList:
    import capo_cloudwatchomni.types.evidence

    out: EvidenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.evidence.deserialize_cbor(item))
    return out


def redact_sensitive(value: EvidenceList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
