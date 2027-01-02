"""Generated from Smithy shape ``com.amazonaws.backupexternal#NasProtocol``."""

from typing import Literal, TypeAlias, cast

NasProtocol: TypeAlias = Literal[
    "NFS_3",
    "NFS_4_1",
    "SMB",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NasProtocol) -> str:
    return value


def _deserialize_json(data: str) -> NasProtocol:
    return cast(NasProtocol, data)
