"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#InvokeModelWithBidirectionalStreamInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime._iter import AnyIterator
from capo_bedrock_runtime.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.bidirectional_input_payload_part


class InvokeModelWithBidirectionalStreamInputChunkMember(TypedDict, closed=True):
    chunk: "capo_bedrock_runtime.types.bidirectional_input_payload_part.BidirectionalInputPayloadPart"


_InvokeModelWithBidirectionalStreamInput: TypeAlias = (
    InvokeModelWithBidirectionalStreamInputChunkMember | UnknownEvent
)
InvokeModelWithBidirectionalStreamInput: TypeAlias = AnyIterator[
    _InvokeModelWithBidirectionalStreamInput
]


def _serialize_event_json(value: _InvokeModelWithBidirectionalStreamInput) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"InvokeModelWithBidirectionalStreamInput: cannot serialize unknown event {name!r}"
            )
        case {"chunk": payload}:
            import capo_bedrock_runtime.types.bidirectional_input_payload_part

            return capo_bedrock_runtime.types.bidirectional_input_payload_part._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(
                f"InvokeModelWithBidirectionalStreamInput: unrecognized variant {value!r}"
            )
