"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensMetricsCategoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_metrics_category_type

StorageLensMetricsCategoryList: TypeAlias = list[
    "capo_s3tables.types.storage_lens_metrics_category_type.StorageLensMetricsCategoryType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensMetricsCategoryList) -> list:
    import capo_s3tables.types.storage_lens_metrics_category_type

    out: list = []
    for item in value:
        out.append(
            capo_s3tables.types.storage_lens_metrics_category_type._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> StorageLensMetricsCategoryList:
    import capo_s3tables.types.storage_lens_metrics_category_type

    out: StorageLensMetricsCategoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3tables.types.storage_lens_metrics_category_type._deserialize_json(
                item
            )
        )
    return out
