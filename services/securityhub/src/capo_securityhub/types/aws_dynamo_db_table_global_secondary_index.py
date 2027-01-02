"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsDynamoDbTableGlobalSecondaryIndex``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_dynamo_db_table_key_schema_list
    import capo_securityhub.types.aws_dynamo_db_table_projection
    import capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput
    import capo_securityhub.types.boolean
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.size_bytes


class AwsDynamoDbTableGlobalSecondaryIndex(TypedDict, closed=True):
    backfilling: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether the index is currently backfilling.</p>"""
    index_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the index.</p>"""
    index_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the index.</p>"""
    index_size_bytes: NotRequired["capo_securityhub.types.size_bytes.SizeBytes"]
    """<p>The total size in bytes of the index.</p>"""
    index_status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The current status of the index.</p> <ul> <li> <p> <code>ACTIVE</code> </p> </li> <li> <p> <code>CREATING</code> </p> </li> <li> <p> <code>DELETING</code> </p> </li> <li> <p> <code>UPDATING</code> </p> </li> </ul>"""
    item_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of items in the index.</p>"""
    key_schema: NotRequired[
        "capo_securityhub.types.aws_dynamo_db_table_key_schema_list.AwsDynamoDbTableKeySchemaList"
    ]
    """<p>The key schema for the index.</p>"""
    projection: NotRequired[
        "capo_securityhub.types.aws_dynamo_db_table_projection.AwsDynamoDbTableProjection"
    ]
    """<p>Attributes that are copied from the table into an index.</p>"""
    provisioned_throughput: NotRequired[
        "capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput.AwsDynamoDbTableProvisionedThroughput"
    ]
    """<p>Information about the provisioned throughput settings for the indexes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsDynamoDbTableGlobalSecondaryIndex) -> dict:
    out: dict = {}
    if "backfilling" in value:
        out["Backfilling"] = value["backfilling"]
    if "index_arn" in value:
        out["IndexArn"] = value["index_arn"]
    if "index_name" in value:
        out["IndexName"] = value["index_name"]
    if "index_size_bytes" in value:
        out["IndexSizeBytes"] = value["index_size_bytes"]
    if "index_status" in value:
        out["IndexStatus"] = value["index_status"]
    if "item_count" in value:
        out["ItemCount"] = value["item_count"]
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
    if "provisioned_throughput" in value:
        import capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput

        out["ProvisionedThroughput"] = (
            capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput._serialize_json(
                value["provisioned_throughput"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsDynamoDbTableGlobalSecondaryIndex:
    out: AwsDynamoDbTableGlobalSecondaryIndex = {}  # type: ignore[typeddict-item]
    if data.get("Backfilling") is not None:
        out["backfilling"] = data["Backfilling"]
    if data.get("IndexArn") is not None:
        out["index_arn"] = data["IndexArn"]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("IndexSizeBytes") is not None:
        out["index_size_bytes"] = data["IndexSizeBytes"]
    if data.get("IndexStatus") is not None:
        out["index_status"] = data["IndexStatus"]
    if data.get("ItemCount") is not None:
        out["item_count"] = data["ItemCount"]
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
    if data.get("ProvisionedThroughput") is not None:
        import capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput

        out["provisioned_throughput"] = (
            capo_securityhub.types.aws_dynamo_db_table_provisioned_throughput._deserialize_json(
                data["ProvisionedThroughput"]
            )
        )
    return out
