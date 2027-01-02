"""Generated from Smithy shape ``com.amazonaws.kendra#DataSourceToIndexFieldMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.data_source_to_index_field_mapping

DataSourceToIndexFieldMappingList: TypeAlias = list[
    "capo_kendra.types.data_source_to_index_field_mapping.DataSourceToIndexFieldMapping"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataSourceToIndexFieldMappingList) -> list:
    import capo_kendra.types.data_source_to_index_field_mapping

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.data_source_to_index_field_mapping._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DataSourceToIndexFieldMappingList:
    import capo_kendra.types.data_source_to_index_field_mapping

    out: DataSourceToIndexFieldMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.data_source_to_index_field_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out
