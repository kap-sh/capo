"""Generated from Smithy shape ``com.amazonaws.assurance#AggregationLevel``."""

from typing import Literal, TypeAlias, cast

"""<p>Whether a single resource's series reports the framework roll-up or one score per control.</p>"""
AggregationLevel: TypeAlias = Literal[
    "FRAMEWORK",
    "CONTROL",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AggregationLevel) -> str:
    return value


def deserialize_cbor(data: str) -> AggregationLevel:
    return cast(AggregationLevel, data)
