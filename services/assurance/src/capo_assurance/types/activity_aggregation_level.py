"""Generated from Smithy shape ``com.amazonaws.assurance#ActivityAggregationLevel``."""

from typing import Literal, TypeAlias, cast

"""<p>The ways to group the results of a resource activities query.</p>"""
ActivityAggregationLevel: TypeAlias = Literal[
    "ACTION",
    "RESOURCE",
    "SESSION",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ActivityAggregationLevel) -> str:
    return value


def deserialize_cbor(data: str) -> ActivityAggregationLevel:
    return cast(ActivityAggregationLevel, data)
