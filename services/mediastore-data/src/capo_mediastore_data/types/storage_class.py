"""Generated from Smithy shape ``com.amazonaws.mediastoredata#StorageClass``."""

from typing import Literal, TypeAlias, cast

StorageClass: TypeAlias = Literal["TEMPORAL",]


# --- restJson1 ser/de ---
def _serialize_json(value: StorageClass) -> str:
    return value


def _deserialize_json(data: str) -> StorageClass:
    return cast(StorageClass, data)
