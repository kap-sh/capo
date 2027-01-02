"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_state

AlertStateList: TypeAlias = list["capo_cloudwatchomni.types.alert_state.AlertState"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlertStateList) -> list:
    import capo_cloudwatchomni.types.alert_state

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.alert_state._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> AlertStateList:
    import capo_cloudwatchomni.types.alert_state

    out: AlertStateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.alert_state._deserialize_cbor(item))
    return out
