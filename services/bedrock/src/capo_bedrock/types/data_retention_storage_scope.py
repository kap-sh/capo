"""Generated from Smithy shape ``com.amazonaws.bedrock#DataRetentionStorageScope``."""

from typing import Literal, TypeAlias, cast

"""<p>Scope addressed by a retention storage operation. Clients must tolerate unknown values.</p>"""
DataRetentionStorageScope: TypeAlias = Literal[
    "account",
    "organization",
    "project",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DataRetentionStorageScope:
    return cast(DataRetentionStorageScope, data)
