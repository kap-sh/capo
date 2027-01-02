"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#InvalidSignalDecoders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.invalid_signal_decoder

InvalidSignalDecoders: TypeAlias = list[
    "capo_iotfleetwise.types.invalid_signal_decoder.InvalidSignalDecoder"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InvalidSignalDecoders:
    import capo_iotfleetwise.types.invalid_signal_decoder

    out: InvalidSignalDecoders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.invalid_signal_decoder._deserialize_aws_json_1_0(
                item
            )
        )
    return out
