"""Generated from Smithy shape ``com.amazonaws.bedrockagent#SupplementalDataStorageLocationType``."""

from typing import Literal, TypeAlias, cast

SupplementalDataStorageLocationType: TypeAlias = Literal["S3",]


# --- restJson1 ser/de ---
def _serialize_json(value: SupplementalDataStorageLocationType) -> str:
    return value


def _deserialize_json(data: str) -> SupplementalDataStorageLocationType:
    return cast(SupplementalDataStorageLocationType, data)
