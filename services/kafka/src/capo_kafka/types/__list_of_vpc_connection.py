"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfVpcConnection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.vpc_connection

__listOfVpcConnection: TypeAlias = list["capo_kafka.types.vpc_connection.VpcConnection"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfVpcConnection:
    import capo_kafka.types.vpc_connection

    out: __listOfVpcConnection = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.vpc_connection._deserialize_json(item))
    return out
