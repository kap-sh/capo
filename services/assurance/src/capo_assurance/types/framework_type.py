"""Generated from Smithy shape ``com.amazonaws.assurance#FrameworkType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of the compliance framework.</p>"""
FrameworkType: TypeAlias = Literal[
    "MANAGED",
    "CUSTOM",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FrameworkType) -> str:
    return value


def _deserialize_cbor(data: str) -> FrameworkType:
    return cast(FrameworkType, data)
