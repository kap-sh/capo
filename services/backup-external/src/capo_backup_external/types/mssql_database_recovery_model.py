"""Generated from Smithy shape ``com.amazonaws.backupexternal#MssqlDatabaseRecoveryModel``."""

from typing import Literal, TypeAlias, cast

MssqlDatabaseRecoveryModel: TypeAlias = Literal[
    "SIMPLE",
    "FULL",
    "BULK_LOGGED",
]


# --- restJson1 ser/de ---
def serialize_json(value: MssqlDatabaseRecoveryModel) -> str:
    return value


def deserialize_json(data: str) -> MssqlDatabaseRecoveryModel:
    return cast(MssqlDatabaseRecoveryModel, data)
