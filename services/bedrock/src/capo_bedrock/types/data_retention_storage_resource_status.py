"""Generated from Smithy shape ``com.amazonaws.bedrock#DataRetentionStorageResourceStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Validation state of a configured destination resource. Clients must tolerate unknown values.</p>"""
DataRetentionStorageResourceStatus: TypeAlias = Literal[
    "pending",
    "active",
    "access_denied",
]


# --- restJson1 ser/de ---
def serialize_json(value: DataRetentionStorageResourceStatus) -> str:
    return value


def deserialize_json(data: str) -> DataRetentionStorageResourceStatus:
    return cast(DataRetentionStorageResourceStatus, data)
