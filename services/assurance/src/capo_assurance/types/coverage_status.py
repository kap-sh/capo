"""Generated from Smithy shape ``com.amazonaws.assurance#CoverageStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether the environment's resource inventory has finished loading.</p>"""
CoverageStatus: TypeAlias = Literal[
    "COMPLETE",
    "PARTIAL",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CoverageStatus) -> str:
    return value


def deserialize_cbor(data: str) -> CoverageStatus:
    return cast(CoverageStatus, data)
