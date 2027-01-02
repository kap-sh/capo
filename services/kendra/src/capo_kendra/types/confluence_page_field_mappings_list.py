"""Generated from Smithy shape ``com.amazonaws.kendra#ConfluencePageFieldMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.confluence_page_to_index_field_mapping

ConfluencePageFieldMappingsList: TypeAlias = list[
    "capo_kendra.types.confluence_page_to_index_field_mapping.ConfluencePageToIndexFieldMapping"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfluencePageFieldMappingsList) -> list:
    import capo_kendra.types.confluence_page_to_index_field_mapping

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.confluence_page_to_index_field_mapping._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ConfluencePageFieldMappingsList:
    import capo_kendra.types.confluence_page_to_index_field_mapping

    out: ConfluencePageFieldMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.confluence_page_to_index_field_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out
