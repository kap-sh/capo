"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_configuration_summary

StorageLensConfigurationSummaryList: TypeAlias = list[
    "capo_s3tables.types.storage_lens_configuration_summary.StorageLensConfigurationSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: StorageLensConfigurationSummaryList) -> list:
    import capo_s3tables.types.storage_lens_configuration_summary

    out: list = []
    for item in value:
        out.append(
            capo_s3tables.types.storage_lens_configuration_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> StorageLensConfigurationSummaryList:
    import capo_s3tables.types.storage_lens_configuration_summary

    out: StorageLensConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3tables.types.storage_lens_configuration_summary.deserialize_json(
                item
            )
        )
    return out
