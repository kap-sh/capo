"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetOmniSloOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.omni_slo


class GetOmniSloOutput(TypedDict, closed=True):
    slo: "capo_cloudwatchomni.types.omni_slo.OmniSlo"
    """The full SLO entity, including its current state."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetOmniSloOutput:
    out: GetOmniSloOutput = {}  # type: ignore[typeddict-item]
    if data.get("slo") is not None:
        import capo_cloudwatchomni.types.omni_slo

        out["slo"] = capo_cloudwatchomni.types.omni_slo._deserialize_cbor(data["slo"])
    else:
        raise DeserializationError("GetOmniSloOutput.slo required")
    return out
