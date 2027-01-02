"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfClientVpcConnection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.client_vpc_connection

__listOfClientVpcConnection: TypeAlias = list[
    "capo_kafka.types.client_vpc_connection.ClientVpcConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfClientVpcConnection:
    import capo_kafka.types.client_vpc_connection

    out: __listOfClientVpcConnection = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.client_vpc_connection._deserialize_json(item))
    return out
