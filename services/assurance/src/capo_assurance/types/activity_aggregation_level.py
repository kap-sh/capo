"""Generated from Smithy shape ``com.amazonaws.assurance#ActivityAggregationLevel``."""

from typing import Literal, TypeAlias

"""<p>The ways to group the results of a resource activities query.</p>"""
ActivityAggregationLevel: TypeAlias = Literal[
    "ACTION",
    "RESOURCE",
    "SESSION",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ActivityAggregationLevel) -> str:
    return value
