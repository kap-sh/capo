"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StartContinuousExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configurations_export_id
    import capo_application_discovery_service.types.data_source
    import capo_application_discovery_service.types.s3_bucket
    import capo_application_discovery_service.types.schema_storage_config
    import capo_application_discovery_service.types.time_stamp


class StartContinuousExportResponse(TypedDict, closed=True):
    export_id: NotRequired[
        "capo_application_discovery_service.types.configurations_export_id.ConfigurationsExportId"
    ]
    """<p>The unique ID assigned to this export.</p>"""
    s3_bucket: NotRequired[
        "capo_application_discovery_service.types.s3_bucket.S3Bucket"
    ]
    """<p>The name of the s3 bucket where the export data parquet files are stored.</p>"""
    start_time: NotRequired[
        "capo_application_discovery_service.types.time_stamp.TimeStamp"
    ]
    """<p>The timestamp representing when the continuous export was started.</p>"""
    data_source: NotRequired[
        "capo_application_discovery_service.types.data_source.DataSource"
    ]
    """<p>The type of data collector used to gather this data (currently only offered for AGENT).</p>"""
    schema_storage_config: NotRequired[
        "capo_application_discovery_service.types.schema_storage_config.SchemaStorageConfig"
    ]
    """<p>A dictionary which describes how the data is stored.</p> <ul> <li> <p> <code>databaseName</code> - the name of the Glue database used to store the schema.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartContinuousExportResponse:
    out: StartContinuousExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("exportId") is not None:
        out["export_id"] = data["exportId"]
    if data.get("s3Bucket") is not None:
        out["s3_bucket"] = data["s3Bucket"]
    if data.get("startTime") is not None:
        import capo_application_discovery_service.types.time_stamp

        out["start_time"] = (
            capo_application_discovery_service.types.time_stamp._deserialize_aws_json_1_1(
                data["startTime"]
            )
        )
    if data.get("dataSource") is not None:
        import capo_application_discovery_service.types.data_source

        out["data_source"] = (
            capo_application_discovery_service.types.data_source._deserialize_aws_json_1_1(
                data["dataSource"]
            )
        )
    if data.get("schemaStorageConfig") is not None:
        import capo_application_discovery_service.types.schema_storage_config

        out["schema_storage_config"] = (
            capo_application_discovery_service.types.schema_storage_config._deserialize_aws_json_1_1(
                data["schemaStorageConfig"]
            )
        )
    return out
