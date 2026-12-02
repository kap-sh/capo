"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateOmniSloOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.omni_slo


class CreateOmniSloOutput(TypedDict, closed=True):
    slo: "capo_cloudwatchomni.types.omni_slo.OmniSlo"
    """The SLO that was created, in the same shape GetOmniSlo returns. The state is absent, because a new SLO has not been evaluated yet."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateOmniSloOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.omni_slo

    out["slo"] = capo_cloudwatchomni.types.omni_slo.serialize_cbor(value["slo"])
    return out


def deserialize_cbor(data: dict) -> CreateOmniSloOutput:
    out: CreateOmniSloOutput = {}  # type: ignore[typeddict-item]
    if data.get("slo") is not None:
        import capo_cloudwatchomni.types.omni_slo

        out["slo"] = capo_cloudwatchomni.types.omni_slo.deserialize_cbor(data["slo"])
    else:
        raise DeserializationError("CreateOmniSloOutput.slo required")
    return out
