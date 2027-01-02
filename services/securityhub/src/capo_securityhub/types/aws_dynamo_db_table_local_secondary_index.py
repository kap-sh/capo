"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsDynamoDbTableLocalSecondaryIndex``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_dynamo_db_table_key_schema_list
    import capo_securityhub.types.aws_dynamo_db_table_projection
    import capo_securityhub.types.non_empty_string


class AwsDynamoDbTableLocalSecondaryIndex(TypedDict, closed=True):
    index_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the index.</p>"""
    index_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the index.</p>"""
    key_schema: NotRequired[
        "capo_securityhub.types.aws_dynamo_db_table_key_schema_list.AwsDynamoDbTableKeySchemaList"
    ]
    """<p>The complete key schema for the index.</p>"""
    projection: NotRequired[
        "capo_securityhub.types.aws_dynamo_db_table_projection.AwsDynamoDbTableProjection"
    ]
    """<p>Attributes that are copied from the table into the index. These are in addition to the primary key attributes and index key attributes, which are automatically projected.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsDynamoDbTableLocalSecondaryIndex) -> dict:
    out: dict = {}
    if "index_arn" in value:
        out["IndexArn"] = value["index_arn"]
    if "index_name" in value:
        out["IndexName"] = value["index_name"]
    if "key_schema" in value:
        import capo_securityhub.types.aws_dynamo_db_table_key_schema_list

        out["KeySchema"] = (
            capo_securityhub.types.aws_dynamo_db_table_key_schema_list._serialize_json(
                value["key_schema"]
            )
        )
    if "projection" in value:
        import capo_securityhub.types.aws_dynamo_db_table_projection

        out["Projection"] = (
            capo_securityhub.types.aws_dynamo_db_table_projection._serialize_json(
                value["projection"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsDynamoDbTableLocalSecondaryIndex:
    out: AwsDynamoDbTableLocalSecondaryIndex = {}  # type: ignore[typeddict-item]
    if data.get("IndexArn") is not None:
        out["index_arn"] = data["IndexArn"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("KeySchema") is not None:
        import capo_securityhub.types.aws_dynamo_db_table_key_schema_list

        out["key_schema"] = (
            capo_securityhub.types.aws_dynamo_db_table_key_schema_list._deserialize_json(
                data["KeySchema"]
            )
        )
    if data.get("Projection") is not None:
        import capo_securityhub.types.aws_dynamo_db_table_projection

        out["projection"] = (
            capo_securityhub.types.aws_dynamo_db_table_projection._deserialize_json(
                data["Projection"]
            )
        )
    return out
