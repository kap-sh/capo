"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensOutputFormat``."""

from typing import Literal, TypeAlias, cast

"""<p>The format of S3 Storage Lens metrics export files.</p>"""
StorageLensOutputFormat: TypeAlias = Literal[
    "CSV",
    "Parquet",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensOutputFormat) -> str:
    return value


def _deserialize_json(data: str) -> StorageLensOutputFormat:
    return cast(StorageLensOutputFormat, data)
