"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AwsDataCatalogTableNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.aws_data_catalog_table_name

AwsDataCatalogTableNames: TypeAlias = list[
    "capo_bedrock_agent.types.aws_data_catalog_table_name.AwsDataCatalogTableName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsDataCatalogTableNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> AwsDataCatalogTableNames:
    return [item for item in data if item is not None]
