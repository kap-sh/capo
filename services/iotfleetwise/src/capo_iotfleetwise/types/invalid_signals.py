"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#InvalidSignals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.invalid_signal

InvalidSignals: TypeAlias = list["capo_iotfleetwise.types.invalid_signal.InvalidSignal"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvalidSignals:
    import capo_iotfleetwise.types.invalid_signal

    out: InvalidSignals = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.invalid_signal._deserialize_aws_json_1_0(item)
        )
    return out
