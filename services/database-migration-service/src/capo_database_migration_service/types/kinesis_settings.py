"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#KinesisSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.message_format_value
    import capo_database_migration_service.types.string


class KinesisSettings(TypedDict, closed=True):
    stream_arn: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the Amazon Kinesis Data Streams endpoint.</p>"""
    message_format: NotRequired[
        "capo_database_migration_service.types.message_format_value.MessageFormatValue"
    ]
    """<p>The output format for the records created on the endpoint. The message format is <code>JSON</code> (default) or <code>JSON_UNFORMATTED</code> (a single line with no tab).</p>"""
    service_access_role_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) for the IAM role that DMS uses to write to the Kinesis data stream. The role must allow the <code>iam:PassRole</code> action.</p>"""
    include_transaction_details: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Provides detailed transaction information from the source database. This information includes a commit timestamp, a log position, and values for <code>transaction_id</code>, previous <code>transaction_id</code>, and <code>transaction_record_id</code> (the record offset within a transaction). The default is <code>false</code>.</p>"""
    include_partition_value: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Shows the partition value within the Kinesis message output, unless the partition type is <code>schema-table-type</code>. The default is <code>false</code>.</p>"""
    partition_include_schema_table: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Prefixes schema and table names to partition values, when the partition type is <code>primary-key-type</code>. Doing this increases data distribution among Kinesis shards. For example, suppose that a SysBench schema has thousands of tables and each table has only limited range for a primary key. In this case, the same primary key is sent from thousands of tables to the same shard, which causes throttling. The default is <code>false</code>.</p>"""
    include_table_alter_operations: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Includes any data definition language (DDL) operations that change the table in the control data, such as <code>rename-table</code>, <code>drop-table</code>, <code>add-column</code>, <code>drop-column</code>, and <code>rename-column</code>. The default is <code>false</code>.</p>"""
    include_control_details: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Shows detailed control information for table definition, column definition, and table and column changes in the Kinesis message output. The default is <code>false</code>.</p>"""
    include_null_and_empty: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Include NULL and empty columns for records migrated to the endpoint. The default is <code>false</code>.</p>"""
    no_hex_prefix: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Set this optional parameter to <code>true</code> to avoid adding a '0x' prefix to raw data in hexadecimal format. For example, by default, DMS adds a '0x' prefix to the LOB column type in hexadecimal format moving from an Oracle source to an Amazon Kinesis target. Use the <code>NoHexPrefix</code> endpoint setting to enable migration of RAW data type columns without adding the '0x' prefix.</p>"""
    use_large_integer_value: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies using the large integer value with Kinesis.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KinesisSettings) -> dict:
    out: dict = {}
    if "stream_arn" in value:
        out["StreamArn"] = value["stream_arn"]
    if "message_format" in value:
        import capo_database_migration_service.types.message_format_value

        out["MessageFormat"] = (
            capo_database_migration_service.types.message_format_value._serialize_aws_json_1_1(
                value["message_format"]
            )
        )
    if "service_access_role_arn" in value:
        out["ServiceAccessRoleArn"] = value["service_access_role_arn"]
    if "include_transaction_details" in value:
        out["IncludeTransactionDetails"] = value["include_transaction_details"]
    if "include_partition_value" in value:
        out["IncludePartitionValue"] = value["include_partition_value"]
    if "partition_include_schema_table" in value:
        out["PartitionIncludeSchemaTable"] = value["partition_include_schema_table"]
    if "include_table_alter_operations" in value:
        out["IncludeTableAlterOperations"] = value["include_table_alter_operations"]
    if "include_control_details" in value:
        out["IncludeControlDetails"] = value["include_control_details"]
    if "include_null_and_empty" in value:
        out["IncludeNullAndEmpty"] = value["include_null_and_empty"]
    if "no_hex_prefix" in value:
        out["NoHexPrefix"] = value["no_hex_prefix"]
    if "use_large_integer_value" in value:
        out["UseLargeIntegerValue"] = value["use_large_integer_value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> KinesisSettings:
    out: KinesisSettings = {}  # type: ignore[typeddict-item]
    if data.get("StreamArn") is not None:
        out["stream_arn"] = data["StreamArn"]
    if data.get("MessageFormat") is not None:
        import capo_database_migration_service.types.message_format_value

        out["message_format"] = (
            capo_database_migration_service.types.message_format_value._deserialize_aws_json_1_1(
                data["MessageFormat"]
            )
        )
    if data.get("ServiceAccessRoleArn") is not None:
        out["service_access_role_arn"] = data["ServiceAccessRoleArn"]
    if data.get("IncludeTransactionDetails") is not None:
        out["include_transaction_details"] = data["IncludeTransactionDetails"]
    if data.get("IncludePartitionValue") is not None:
        out["include_partition_value"] = data["IncludePartitionValue"]
    if data.get("PartitionIncludeSchemaTable") is not None:
        out["partition_include_schema_table"] = data["PartitionIncludeSchemaTable"]
    if data.get("IncludeTableAlterOperations") is not None:
        out["include_table_alter_operations"] = data["IncludeTableAlterOperations"]
    if data.get("IncludeControlDetails") is not None:
        out["include_control_details"] = data["IncludeControlDetails"]
    if data.get("IncludeNullAndEmpty") is not None:
        out["include_null_and_empty"] = data["IncludeNullAndEmpty"]
    if data.get("NoHexPrefix") is not None:
        out["no_hex_prefix"] = data["NoHexPrefix"]
    if data.get("UseLargeIntegerValue") is not None:
        out["use_large_integer_value"] = data["UseLargeIntegerValue"]
    return out
