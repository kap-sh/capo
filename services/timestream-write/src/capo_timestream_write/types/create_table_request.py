"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#CreateTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.magnetic_store_write_properties
    import capo_timestream_write.types.resource_create_api_name
    import capo_timestream_write.types.retention_properties
    import capo_timestream_write.types.schema
    import capo_timestream_write.types.tag_list


class CreateTableRequest(TypedDict, closed=True):
    database_name: (
        "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName"
    )
    """<p>The name of the Timestream database.</p>"""
    table_name: (
        "capo_timestream_write.types.resource_create_api_name.ResourceCreateAPIName"
    )
    """<p>The name of the Timestream table.</p>"""
    retention_properties: NotRequired[
        "capo_timestream_write.types.retention_properties.RetentionProperties"
    ]
    """<p>The duration for which your time-series data must be stored in the memory store and the magnetic store.</p>"""
    tags: NotRequired["capo_timestream_write.types.tag_list.TagList"]
    """<p> A list of key-value pairs to label the table. </p>"""
    magnetic_store_write_properties: NotRequired[
        "capo_timestream_write.types.magnetic_store_write_properties.MagneticStoreWriteProperties"
    ]
    """<p>Contains properties to set on the table when enabling magnetic store writes.</p>"""
    schema: NotRequired["capo_timestream_write.types.schema.Schema"]
    """<p> The schema of the table. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateTableRequest) -> dict:
    out: dict = {}
    out["DatabaseName"] = value["database_name"]
    out["TableName"] = value["table_name"]
    if "retention_properties" in value:
        import capo_timestream_write.types.retention_properties

        out["RetentionProperties"] = (
            capo_timestream_write.types.retention_properties._serialize_aws_json_1_0(
                value["retention_properties"]
            )
        )
    if "tags" in value:
        import capo_timestream_write.types.tag_list

        out["Tags"] = capo_timestream_write.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    if "magnetic_store_write_properties" in value:
        import capo_timestream_write.types.magnetic_store_write_properties

        out["MagneticStoreWriteProperties"] = (
            capo_timestream_write.types.magnetic_store_write_properties._serialize_aws_json_1_0(
                value["magnetic_store_write_properties"]
            )
        )
    if "schema" in value:
        import capo_timestream_write.types.schema

        out["Schema"] = capo_timestream_write.types.schema._serialize_aws_json_1_0(
            value["schema"]
        )
    return out
