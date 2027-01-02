"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensOutputSchemaVersion``."""

from typing import Literal, TypeAlias, cast

"""<p>The schema version of S3 Storage Lens metrics export files.</p>"""
StorageLensOutputSchemaVersion: TypeAlias = Literal["V_1",]


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensOutputSchemaVersion) -> str:
    return value


def _deserialize_json(data: str) -> StorageLensOutputSchemaVersion:
    return cast(StorageLensOutputSchemaVersion, data)
