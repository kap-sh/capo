"""Generated from Smithy shape ``com.amazonaws.assurance#AggregationLevel``."""

from typing import Literal, TypeAlias

"""<p>Whether a single resource's series reports the framework roll-up or one score per control.</p>"""
AggregationLevel: TypeAlias = Literal[
    "FRAMEWORK",
    "CONTROL",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AggregationLevel) -> str:
    return value
