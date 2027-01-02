"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation

ObservationList: TypeAlias = list["capo_cloudwatchomni.types.observation.Observation"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ObservationList:
    import capo_cloudwatchomni.types.observation

    out: ObservationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.observation._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ObservationList) -> list[Any]:
    import capo_cloudwatchomni.types.observation

    return [
        capo_cloudwatchomni.types.observation._redact_sensitive(item) for item in value
    ]
