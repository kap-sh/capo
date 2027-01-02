"""Generated from Smithy shape ``com.amazonaws.assurance#ScopeType``."""

from typing import Literal, TypeAlias, cast

"""<p>The breadth of a permission set assignment. Your code should handle values that aren't listed.</p>"""
ScopeType: TypeAlias = Literal[
    "ENVIRONMENT",
    "PROJECT",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ScopeType) -> str:
    return value


def _deserialize_cbor(data: str) -> ScopeType:
    return cast(ScopeType, data)
