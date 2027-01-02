"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#Table``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.date
    import capo_timestream_write.types.magnetic_store_write_properties
    import capo_timestream_write.types.resource_name
    import capo_timestream_write.types.retention_properties
    import capo_timestream_write.types.schema
    import capo_timestream_write.types.string
    import capo_timestream_write.types.table_status


class Table(TypedDict, closed=True):
    arn: NotRequired["capo_timestream_write.types.string.String"]
    """<p>The Amazon Resource Name that uniquely identifies this table.</p>"""
    table_name: NotRequired["capo_timestream_write.types.resource_name.ResourceName"]
    """<p>The name of the Timestream table.</p>"""
    database_name: NotRequired["capo_timestream_write.types.resource_name.ResourceName"]
    """<p>The name of the Timestream database that contains this table.</p>"""
    table_status: NotRequired["capo_timestream_write.types.table_status.TableStatus"]
    """<p>The current state of the table:</p> <ul> <li> <p> <code>DELETING</code> - The table is being deleted.</p> </li> <li> <p> <code>ACTIVE</code> - The table is ready for use.</p> </li> </ul>"""
    retention_properties: NotRequired[
        "capo_timestream_write.types.retention_properties.RetentionProperties"
    ]
    """<p>The retention duration for the memory store and magnetic store.</p>"""
    creation_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream table was created. </p>"""
    last_updated_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream table was last updated.</p>"""
    magnetic_store_write_properties: NotRequired[
        "capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties"
    ]
    """<p>Contains properties to set on the table when enabling magnetic store writes.</p>"""
    schema: NotRequired["capo_timestream_write.types.schema.Schema"]
    """<p> The schema of the table. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Table:
    out: Table = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableStatus") is not None:
        import capo_timestream_write.types.table_status

        out["table_status"] = (
            capo_timestream_write.types.table_status._deserialize_aws_json_1_0(
                data["TableStatus"]
            )
        )
    if data.get("RetentionProperties") is not None:
        import capo_timestream_write.types.retention_properties

        out["retention_properties"] = (
            capo_timestream_write.types.retention_properties._deserialize_aws_json_1_0(
                data["RetentionProperties"]
            )
        )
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
    if data.get("MagneticStoreWriteProperties") is not None:
        import capo_timestream_write.types.magnetic_store_write_properties

        out["magnetic_store_write_properties"] = (
            capo_timestream_write.types.magnetic_store_write_properties._deserialize_aws_json_1_0(
                data["MagneticStoreWriteProperties"]
            )
        )
    if data.get("Schema") is not None:
        import capo_timestream_write.types.schema

        out["schema"] = capo_timestream_write.types.schema._deserialize_aws_json_1_0(
            data["Schema"]
        )
    return out
