"""Generated from Smithy shape ``com.amazonaws.assurance#LinkSource``."""

from typing import Literal, TypeAlias, cast

"""<p>The source of a link. Your code should handle values that aren't listed.</p>"""
LinkSource: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: LinkSource) -> str:
    return value


def deserialize_cbor(data: str) -> LinkSource:
    return cast(LinkSource, data)
