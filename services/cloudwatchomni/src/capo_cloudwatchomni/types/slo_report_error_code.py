"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportErrorCode``."""

from typing import Literal, TypeAlias, cast

"""Why BatchGetOmniSloReport could not report on an SLO."""
SloReportErrorCode: TypeAlias = Literal["NOT_FOUND",]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> SloReportErrorCode:
    return cast(SloReportErrorCode, data)
