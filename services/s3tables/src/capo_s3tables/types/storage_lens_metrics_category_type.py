"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensMetricsCategoryType``."""

from typing import Literal, TypeAlias, cast

"""<p>A category of S3 Storage Lens for Tables metrics.</p>"""
StorageLensMetricsCategoryType: TypeAlias = Literal[
    "ActivityMetrics",
    "MaintenanceMetrics",
    "StorageMetrics",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensMetricsCategoryType) -> str:
    return value


def _deserialize_json(data: str) -> StorageLensMetricsCategoryType:
    return cast(StorageLensMetricsCategoryType, data)
