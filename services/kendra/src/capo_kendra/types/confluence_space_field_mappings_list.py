"""Generated from Smithy shape ``com.amazonaws.kendra#ConfluenceSpaceFieldMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.confluence_space_to_index_field_mapping

ConfluenceSpaceFieldMappingsList: TypeAlias = list[
    "capo_kendra.types.confluence_space_to_index_field_mapping.ConfluenceSpaceToIndexFieldMapping"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfluenceSpaceFieldMappingsList) -> list:
    import capo_kendra.types.confluence_space_to_index_field_mapping

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.confluence_space_to_index_field_mapping._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConfluenceSpaceFieldMappingsList:
    import capo_kendra.types.confluence_space_to_index_field_mapping

    out: ConfluenceSpaceFieldMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.confluence_space_to_index_field_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out
