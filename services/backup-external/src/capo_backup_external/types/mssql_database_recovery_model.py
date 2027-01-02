"""Generated from Smithy shape ``com.amazonaws.backupexternal#MssqlDatabaseRecoveryModel``."""

from typing import Literal, TypeAlias, cast

MssqlDatabaseRecoveryModel: TypeAlias = Literal[
    "SIMPLE",
    "FULL",
    "BULK_LOGGED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> MssqlDatabaseRecoveryModel:
    return cast(MssqlDatabaseRecoveryModel, data)
