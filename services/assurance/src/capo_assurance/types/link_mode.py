"""Generated from Smithy shape ``com.amazonaws.assurance#LinkMode``."""

from typing import Literal, TypeAlias, cast

"""<p>How an evidence item is linked to controls. Your code should handle values that aren't listed.</p>"""
LinkMode: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
    "DISABLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LinkMode) -> str:
    return value


def _deserialize_cbor(data: str) -> LinkMode:
    return cast(LinkMode, data)
