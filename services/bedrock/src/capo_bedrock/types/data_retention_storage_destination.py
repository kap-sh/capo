"""Generated from Smithy shape ``com.amazonaws.bedrock#DataRetentionStorageDestination``."""

from typing import Literal, TypeAlias, cast

"""<p>Where a scope's retained data is delivered. Clients must tolerate unknown values.</p>"""
DataRetentionStorageDestination: TypeAlias = Literal[
    "customer_managed",
    "amazon_managed",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataRetentionStorageDestination) -> str:
    return value


def _deserialize_json(data: str) -> DataRetentionStorageDestination:
    return cast(DataRetentionStorageDestination, data)
