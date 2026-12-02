"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation

ObservationList: TypeAlias = list["capo_cloudwatchomni.types.observation.Observation"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationList) -> list:
    import capo_cloudwatchomni.types.observation

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ObservationList:
    import capo_cloudwatchomni.types.observation

    out: ObservationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.observation.deserialize_cbor(item))
    return out


def redact_sensitive(value: ObservationList) -> list[Any]:
    import capo_cloudwatchomni.types.observation

    return [
        capo_cloudwatchomni.types.observation.redact_sensitive(item) for item in value
    ]
