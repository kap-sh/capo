"""Generated from Smithy shape ``com.amazonaws.firehose#DatabaseSourceDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.database_column_include_or_exclude_list
    import capo_firehose.types.database_column_list
    import capo_firehose.types.database_endpoint
    import capo_firehose.types.database_list
    import capo_firehose.types.database_port
    import capo_firehose.types.database_snapshot_info_list
    import capo_firehose.types.database_source_authentication_configuration
    import capo_firehose.types.database_source_vpc_configuration
    import capo_firehose.types.database_table_list
    import capo_firehose.types.database_table_name
    import capo_firehose.types.database_type
    import capo_firehose.types.ssl_mode


class DatabaseSourceDescription(TypedDict, closed=True):
    type: NotRequired["capo_firehose.types.database_type.DatabaseType"]
    """<p>The type of database engine. This can be one of the following values. </p> <ul> <li> <p>MySQL</p> </li> <li> <p>PostgreSQL</p> </li> </ul> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    endpoint: NotRequired["capo_firehose.types.database_endpoint.DatabaseEndpoint"]
    """<p> The endpoint of the database server. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    port: NotRequired["capo_firehose.types.database_port.DatabasePort"]
    """<p>The port of the database. This can be one of the following values.</p> <ul> <li> <p>3306 for MySQL database type</p> </li> <li> <p>5432 for PostgreSQL database type</p> </li> </ul> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    ssl_mode: NotRequired["capo_firehose.types.ssl_mode.SSLMode"]
    """<p> The mode to enable or disable SSL when Firehose connects to the database endpoint. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    databases: NotRequired["capo_firehose.types.database_list.DatabaseList"]
    """<p> The list of database patterns in source database endpoint for Firehose to read from. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    tables: NotRequired["capo_firehose.types.database_table_list.DatabaseTableList"]
    """<p> The list of table patterns in source database endpoint for Firehose to read from. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    columns: NotRequired["capo_firehose.types.database_column_list.DatabaseColumnList"]
    """<p> The list of column patterns in source database endpoint for Firehose to read from. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    surrogate_keys: NotRequired[
        "capo_firehose.types.database_column_include_or_exclude_list.DatabaseColumnIncludeOrExcludeList"
    ]
    """<p> The optional list of table and column names used as unique key columns when taking snapshot if the tables don’t have primary keys configured. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    snapshot_watermark_table: NotRequired[
        "capo_firehose.types.database_table_name.DatabaseTableName"
    ]
    """<p> The fully qualified name of the table in source database endpoint that Firehose uses to track snapshot progress. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    snapshot_info: NotRequired[
        "capo_firehose.types.database_snapshot_info_list.DatabaseSnapshotInfoList"
    ]
    """<p> The structure that describes the snapshot information of a table in source database endpoint that Firehose reads. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    database_source_authentication_configuration: NotRequired[
        "capo_firehose.types.database_source_authentication_configuration.DatabaseSourceAuthenticationConfiguration"
    ]
    """<p> The structure to configure the authentication methods for Firehose to connect to source database endpoint. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""
    database_source_vpc_configuration: NotRequired[
        "capo_firehose.types.database_source_vpc_configuration.DatabaseSourceVPCConfiguration"
    ]
    """<p> The details of the VPC Endpoint Service which Firehose uses to create a PrivateLink to the database. </p> <p>Amazon Data Firehose is in preview release and is subject to change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DatabaseSourceDescription:
    out: DatabaseSourceDescription = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_firehose.types.database_type

        out["type"] = capo_firehose.types.database_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    if data.get("SSLMode") is not None:
        import capo_firehose.types.ssl_mode

        out["ssl_mode"] = capo_firehose.types.ssl_mode._deserialize_aws_json_1_1(
            data["SSLMode"]
        )
    if data.get("Databases") is not None:
        import capo_firehose.types.database_list

        out["databases"] = capo_firehose.types.database_list._deserialize_aws_json_1_1(
            data["Databases"]
        )
    if data.get("Tables") is not None:
        import capo_firehose.types.database_table_list

        out["tables"] = (
            capo_firehose.types.database_table_list._deserialize_aws_json_1_1(
                data["Tables"]
            )
        )
    if data.get("Columns") is not None:
        import capo_firehose.types.database_column_list

        out["columns"] = (
            capo_firehose.types.database_column_list._deserialize_aws_json_1_1(
                data["Columns"]
            )
        )
    if data.get("SurrogateKeys") is not None:
        import capo_firehose.types.database_column_include_or_exclude_list

        out["surrogate_keys"] = (
            capo_firehose.types.database_column_include_or_exclude_list._deserialize_aws_json_1_1(
                data["SurrogateKeys"]
            )
        )
    if data.get("SnapshotWatermarkTable") is not None:
        out["snapshot_watermark_table"] = data["SnapshotWatermarkTable"]
    if data.get("SnapshotInfo") is not None:
        import capo_firehose.types.database_snapshot_info_list

        out["snapshot_info"] = (
            capo_firehose.types.database_snapshot_info_list._deserialize_aws_json_1_1(
                data["SnapshotInfo"]
            )
        )
    if data.get("DatabaseSourceAuthenticationConfiguration") is not None:
        import capo_firehose.types.database_source_authentication_configuration

        out["database_source_authentication_configuration"] = (
            capo_firehose.types.database_source_authentication_configuration._deserialize_aws_json_1_1(
                data["DatabaseSourceAuthenticationConfiguration"]
            )
        )
    if data.get("DatabaseSourceVPCConfiguration") is not None:
        import capo_firehose.types.database_source_vpc_configuration

        out["database_source_vpc_configuration"] = (
            capo_firehose.types.database_source_vpc_configuration._deserialize_aws_json_1_1(
                data["DatabaseSourceVPCConfiguration"]
            )
        )
    return out
