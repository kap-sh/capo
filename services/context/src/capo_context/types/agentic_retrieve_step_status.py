"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStepStatus``."""

from typing import Literal, TypeAlias, cast

AgenticRetrieveStepStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgenticRetrieveStepStatus:
    return cast(AgenticRetrieveStepStatus, data)
