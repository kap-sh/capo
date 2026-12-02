"""Generated from Smithy shape ``com.amazonaws.assurance#ControlType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of the control.</p>"""
ControlType: TypeAlias = Literal[
    "MANAGED",
    "CUSTOM",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlType) -> str:
    return value


def deserialize_cbor(data: str) -> ControlType:
    return cast(ControlType, data)
