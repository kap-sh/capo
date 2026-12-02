"""Generated from Smithy shape ``com.amazonaws.context#CreateConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_context.types.access_config
    import capo_context.types.connection_arn_string
    import capo_context.types.connection_failure
    import capo_context.types.connection_id
    import capo_context.types.connection_status
    import capo_context.types.data_source_reference
    import capo_context.types.data_source_scope
    import capo_context.types.glue_connection_mapping_list
    import capo_context.types.ingestion_config
    import capo_context.types.resource_name
    import capo_context.types.resource_sub_status
    import capo_context.types.sync_schedule


class CreateConnectionResponse(TypedDict, closed=True):
    id: "capo_context.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""
    arn: "capo_context.types.connection_arn_string.ConnectionArnString"
    """<p>The ARN of the connection.</p>"""
    name: "capo_context.types.resource_name.ResourceName"
    """<p>The name of the connection. You set it when you create the connection and can change it with UpdateConnection. Uses the same constraints as an agent context name. Always present.</p>"""
    data_source: "capo_context.types.data_source_reference.DataSourceReference"
    """<p>The typed reference to the external data source that this connection binds to. Its <code>type</code>, the authoritative kind of data source, is in <code>dataSource.type</code>.</p>"""
    scope: NotRequired["capo_context.types.data_source_scope.DataSourceScope"]
    """<p>The hierarchical subset of the data source this connection ingests.</p>"""
    access_config: NotRequired["capo_context.types.access_config.AccessConfig"]
    """<p>Per-connection access configuration: the IAM role used for data access.</p>"""
    sync_schedule: NotRequired["capo_context.types.sync_schedule.SyncSchedule"]
    """<p>The effective sync schedule. Present for <code>DATABRICKS</code> and <code>SNOWFLAKE</code> connections (<code>DAILY</code> if you didn't specify one). Absent for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections, which are event-driven.</p>"""
    ingestion_config: NotRequired["capo_context.types.ingestion_config.IngestionConfig"]
    """<p>The connection's ingestion configuration (the IAM role a data producer assumes to push into this connection). Absent when no ingestion role is configured.</p>"""
    glue_connection_mappings: NotRequired[
        "capo_context.types.glue_connection_mapping_list.GlueConnectionMappingList"
    ]
    """<p>The AWS Glue connection for each <code>redshiftNamespace</code>, each <code>rdsInstance</code> and <code>rdsDatabase</code> pair, or each <code>snowflakeDatabase</code> in <code>scope</code>. Absent when none is configured.</p>"""
    status: "capo_context.types.connection_status.ConnectionStatus"
    """<p>The connection's status. Valid values:</p> <ul> <li> <p> <code>CREATING</code> - Validation or provisioning is still in progress.</p> </li> <li> <p> <code>ACTIVE</code> - The data source is reachable and, for a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> connection, AWS Glue has provisioned catalog synchronization and returned its crawler ARN. This doesn't mean that a crawl has started or completed.</p> </li> <li> <p> <code>UPDATING</code> - The connection is being updated.</p> </li> <li> <p> <code>DELETING</code> - The connection is being deleted.</p> </li> <li> <p> <code>FAILED</code> - Validation or provisioning failed, and the connection can't recover.</p> </li> </ul>"""
    failure: NotRequired["capo_context.types.connection_failure.ConnectionFailure"]
    """<p>The reason the connection is FAILED. Absent in every other status.</p>"""
    sub_status: NotRequired["capo_context.types.resource_sub_status.ResourceSubStatus"]
    """<p>The last milestone a third-party connection's lifecycle reached. Present in two statuses: CREATING, where it shows the resources provisioned so far, and DELETING, where it shows the resources removed so far. Absent in every other status and while nothing has been done yet in the current direction. CREATING at GLUE_CONNECTION_VALIDATED on a connection created with <code>publish: false</code> means it is waiting for UpdateConnection <code>publish: true</code>.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the connection was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>When the resource last changed. Equal to <code>createdAt</code> until the first update.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateConnectionResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    import capo_context.types.data_source_reference

    out["dataSource"] = capo_context.types.data_source_reference.serialize_cbor(
        value["data_source"]
    )
    if "scope" in value:
        import capo_context.types.data_source_scope

        out["scope"] = capo_context.types.data_source_scope.serialize_cbor(
            value["scope"]
        )
    if "access_config" in value:
        import capo_context.types.access_config

        out["accessConfig"] = capo_context.types.access_config.serialize_cbor(
            value["access_config"]
        )
    if "sync_schedule" in value:
        import capo_context.types.sync_schedule

        out["syncSchedule"] = capo_context.types.sync_schedule.serialize_cbor(
            value["sync_schedule"]
        )
    if "ingestion_config" in value:
        import capo_context.types.ingestion_config

        out["ingestionConfig"] = capo_context.types.ingestion_config.serialize_cbor(
            value["ingestion_config"]
        )
    if "glue_connection_mappings" in value:
        import capo_context.types.glue_connection_mapping_list

        out["glueConnectionMappings"] = (
            capo_context.types.glue_connection_mapping_list.serialize_cbor(
                value["glue_connection_mappings"]
            )
        )
    import capo_context.types.connection_status

    out["status"] = capo_context.types.connection_status.serialize_cbor(value["status"])
    if "failure" in value:
        import capo_context.types.connection_failure

        out["failure"] = capo_context.types.connection_failure.serialize_cbor(
            value["failure"]
        )
    if "sub_status" in value:
        import capo_context.types.resource_sub_status

        out["subStatus"] = capo_context.types.resource_sub_status.serialize_cbor(
            value["sub_status"]
        )
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> CreateConnectionResponse:
    out: CreateConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("dataSource") is not None:
        import capo_context.types.data_source_reference

        out["data_source"] = capo_context.types.data_source_reference.deserialize_cbor(
            data["dataSource"]
        )
    else:
        raise DeserializationError("CreateConnectionResponse.data_source required")
    if data.get("scope") is not None:
        import capo_context.types.data_source_scope

        out["scope"] = capo_context.types.data_source_scope.deserialize_cbor(
            data["scope"]
        )
    if data.get("accessConfig") is not None:
        import capo_context.types.access_config

        out["access_config"] = capo_context.types.access_config.deserialize_cbor(
            data["accessConfig"]
        )
    if data.get("syncSchedule") is not None:
        import capo_context.types.sync_schedule

        out["sync_schedule"] = capo_context.types.sync_schedule.deserialize_cbor(
            data["syncSchedule"]
        )
    if data.get("ingestionConfig") is not None:
        import capo_context.types.ingestion_config

        out["ingestion_config"] = capo_context.types.ingestion_config.deserialize_cbor(
            data["ingestionConfig"]
        )
    if data.get("glueConnectionMappings") is not None:
        import capo_context.types.glue_connection_mapping_list

        out["glue_connection_mappings"] = (
            capo_context.types.glue_connection_mapping_list.deserialize_cbor(
                data["glueConnectionMappings"]
            )
        )
    if data.get("status") is not None:
        import capo_context.types.connection_status

        out["status"] = capo_context.types.connection_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.connection_status.ConnectionStatus", ""
        )
    if data.get("failure") is not None:
        import capo_context.types.connection_failure

        out["failure"] = capo_context.types.connection_failure.deserialize_cbor(
            data["failure"]
        )
    if data.get("subStatus") is not None:
        import capo_context.types.resource_sub_status

        out["sub_status"] = capo_context.types.resource_sub_status.deserialize_cbor(
            data["subStatus"]
        )
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
