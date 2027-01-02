"""Generated from Smithy shape ``com.amazonaws.context#TraceAnalysisStatus``."""

from typing import Literal, TypeAlias, cast

TraceAnalysisStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TraceAnalysisStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> TraceAnalysisStatus:
    return cast(TraceAnalysisStatus, data)
