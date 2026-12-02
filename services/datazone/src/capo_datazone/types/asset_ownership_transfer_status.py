"""Generated from Smithy shape ``com.amazonaws.datazone#AssetOwnershipTransferStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of an asset ownership transfer, which indicates whether the transfer is in progress, succeeded, or failed.</p>"""
AssetOwnershipTransferStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: AssetOwnershipTransferStatus) -> str:
    return value


def deserialize_json(data: str) -> AssetOwnershipTransferStatus:
    return cast(AssetOwnershipTransferStatus, data)
