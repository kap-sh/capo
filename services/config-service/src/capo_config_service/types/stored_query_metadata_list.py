"""Generated from Smithy shape ``com.amazonaws.configservice#StoredQueryMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.stored_query_metadata

StoredQueryMetadataList: TypeAlias = list[
    "capo_config_service.types.stored_query_metadata.StoredQueryMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StoredQueryMetadataList:
    import capo_config_service.types.stored_query_metadata

    out: StoredQueryMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.stored_query_metadata._deserialize_aws_json_1_1(
                item
            )
        )
    return out
