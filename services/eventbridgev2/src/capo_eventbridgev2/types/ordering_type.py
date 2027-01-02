"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#OrderingType``."""

from typing import Literal, TypeAlias, cast

"""<p>Delivery ordering mode of a subscriber: FIFO delivers events in order within an event group; UNORDERED delivers without an ordering guarantee.</p>"""
OrderingType: TypeAlias = Literal[
    "FIFO",
    "UNORDERED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrderingType) -> str:
    return value


def _deserialize_cbor(data: str) -> OrderingType:
    return cast(OrderingType, data)
