"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#Database``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.date
    import capo_timestream_write.types.long
    import capo_timestream_write.types.resource_name
    import capo_timestream_write.types.string
    import capo_timestream_write.types.string_value2048


class Database(TypedDict, closed=True):
    arn: NotRequired["capo_timestream_write.types.string.String"]
    """<p>The Amazon Resource Name that uniquely identifies this database.</p>"""
    database_name: NotRequired["capo_timestream_write.types.resource_name.ResourceName"]
    """<p>The name of the Timestream database.</p>"""
    table_count: "capo_timestream_write.types.long.Long"
    """<p>The total number of tables found within a Timestream database. </p>"""
    kms_key_id: NotRequired[
        "capo_timestream_write.types.string_value2048.StringValue2048"
    ]
    """<p>The identifier of the KMS key used to encrypt the data stored in the database.</p>"""
    creation_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the database was created, calculated from the Unix epoch time.</p>"""
    last_updated_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p> The last time that this database was updated. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Database:
    out: Database = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableCount") is not None:
        out["table_count"] = data["TableCount"]
    else:
        out["table_count"] = 0
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("CreationTime") is not None:
        import capo_timestream_write.types.date

        out["creation_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["CreationTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_timestream_write.types.date

        out["last_updated_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["LastUpdatedTime"]
            )
        )
    return out
