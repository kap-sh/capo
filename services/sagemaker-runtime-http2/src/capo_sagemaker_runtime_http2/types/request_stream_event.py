"""Generated from Smithy shape ``com.amazonaws.sagemakerruntimehttp2#RequestStreamEvent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker_runtime_http2._iter import AnyIterator
from capo_sagemaker_runtime_http2.types._unknown import UnknownEvent

if TYPE_CHECKING:
    import capo_sagemaker_runtime_http2.types.request_payload_part


class RequestStreamEventPayloadPartMember(TypedDict, closed=True):
    PayloadPart: (
        "capo_sagemaker_runtime_http2.types.request_payload_part.RequestPayloadPart"
    )


_RequestStreamEvent: TypeAlias = RequestStreamEventPayloadPartMember | UnknownEvent
RequestStreamEvent: TypeAlias = AnyIterator[_RequestStreamEvent]


def _serialize_event_json(value: _RequestStreamEvent) -> bytes:
    match value:
        case {"$unknown": {"name": name}}:
            raise ValueError(
                f"RequestStreamEvent: cannot serialize unknown event {name!r}"
            )
        case {"PayloadPart": payload}:
            import capo_sagemaker_runtime_http2.types.request_payload_part

            return capo_sagemaker_runtime_http2.types.request_payload_part._serialize_event_json(
                payload
            )
        case _:
            raise ValueError(f"RequestStreamEvent: unrecognized variant {value!r}")
