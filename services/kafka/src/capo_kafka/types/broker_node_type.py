"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerNodeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The broker type of an individual broker node. STANDARD: a Standard broker. EXPRESS: an Express broker. A cluster contains brokers of both types while an UpdateBrokerType operation upgrades it in place from Standard brokers to Express brokers.</p>"""
BrokerNodeType: TypeAlias = Literal[
    "STANDARD",
    "EXPRESS",
]


# --- restJson1 ser/de ---
def serialize_json(value: BrokerNodeType) -> str:
    return value


def deserialize_json(data: str) -> BrokerNodeType:
    return cast(BrokerNodeType, data)
