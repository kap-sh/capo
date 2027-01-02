"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceContent``."""

from typing import TypeAlias

EvidenceContent: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EvidenceContent) -> EvidenceContent:
    return value


def _deserialize_cbor(data: EvidenceContent) -> EvidenceContent:
    return data
