"""Generated from Smithy shape ``com.amazonaws.context#UpdateConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import capo_context.types.access_config
    import capo_context.types.connection_identifier
    import capo_context.types.data_source_scope
    import capo_context.types.glue_connection_mapping_list
    import capo_context.types.ingestion_config
    import capo_context.types.resource_name
    import capo_context.types.sync_schedule


class UpdateConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection to update, by its ID (which starts with <code>conn-</code>) or its ARN.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>The new name. If you omit it, the name is unchanged.</p>"""
    scope: NotRequired["capo_context.types.data_source_scope.DataSourceScope"]
    """<p>The new ingestion scope for the connection. If you omit it, the existing scope is unchanged. The rules of <code>CreateConnectionRequest.scope</code> apply, with the following additions:</p> <ul> <li> <p>A <code>DATABRICKS</code> or <code>SNOWFLAKE</code> scope names at most one <code>databricksCatalog</code> or <code>snowflakeDatabase</code>, unless the existing scope already names each one.</p> </li> <li> <p>If the stored scope has a selector with a <code>glueService</code> segment, the new scope can't be empty. Every selector that it adds must also have a <code>glueService</code> segment. Otherwise, the request fails with <code>ValidationException</code>. You can keep a selector that the stored scope already has, so resending the stored scope unchanged succeeds.</p> </li> </ul>"""
    access_config: NotRequired["capo_context.types.access_config.AccessConfig"]
    """<p>The updated access configuration for the data source. If you omit it, the existing configuration is unchanged. If you provide one, it replaces the stored configuration, including its variant.</p> <p>For <code>DATABRICKS</code> and <code>SNOWFLAKE</code>, a configuration with no variant clears a stored <code>iamRole</code>, and the connection is then returned with no <code>accessConfig</code>.</p> <p>For <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code>, you cannot add or remove the <code>iamRole</code>. An update that adds an <code>iamRole</code> to a connection stored without one fails with <code>ValidationException</code>. So does an update that provides a configuration without <code>iamRole</code> for a connection that has one. You can replace a stored role with another role. To change how such a connection reads its data source, delete the connection and create it again.</p>"""
    sync_schedule: NotRequired["capo_context.types.sync_schedule.SyncSchedule"]
    """<p>The new sync schedule for a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> source. If you omit it, the existing schedule is unchanged. Not accepted for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections.</p>"""
    ingestion_config: "capo_context.types.ingestion_config.IngestionConfig"
    """<p>The ingestion configuration: the IAM role that a data producer assumes to push data into this connection. Required on every update, so that an existing connection always has an ingestion role that AWS Context can authorize. You must have <code>iam:PassRole</code> permission to pass this role to the data producer, and the role must be in your account. You can't clear the role.</p>"""
    glue_connection_mappings: NotRequired[
        "capo_context.types.glue_connection_mapping_list.GlueConnectionMappingList"
    ]
    """<p>The AWS Glue connection for each <code>redshiftNamespace</code>, and for each <code>rdsInstance</code> and <code>rdsDatabase</code> pair, in <code>scope</code>. If you omit it, the stored list is kept. A list replaces the stored list, and an empty list clears it. If the update changes <code>scope</code>, or changes the role of a connection to another account's catalog, AWS Context validates the kept list again. The rules are those of <code>CreateConnectionRequest.glueConnectionMappings</code>. You can't change the list of a <code>SNOWFLAKE</code> connection, which is keyed by <code>snowflakeDatabase</code>: omit it or send it unchanged.</p>"""
    publish: NotRequired["bool"]
    """<p>Specifies whether to publish a third-party connection created with <code>publish: false</code>. If <code>true</code>, AWS Context configures catalog synchronization. The connection moves to ACTIVE when AWS Glue finishes provisioning the managed crawler. This has no effect on an ACTIVE connection. <code>false</code> is not accepted, because a connection can't be unpublished. Delete the connection instead.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateConnectionRequest) -> dict:
    out: dict = {}
    out["connectionId"] = value["connection_id"]
    if "name" in value:
        out["name"] = value["name"]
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
    if "publish" in value:
        out["publish"] = value["publish"]
    return out


def deserialize_cbor(data: dict) -> UpdateConnectionRequest:
    out: UpdateConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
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
    else:
        raise DeserializationError("UpdateConnectionRequest.ingestion_config required")
    if data.get("glueConnectionMappings") is not None:
        import capo_context.types.glue_connection_mapping_list

        out["glue_connection_mappings"] = (
            capo_context.types.glue_connection_mapping_list.deserialize_cbor(
                data["glueConnectionMappings"]
            )
        )
    if data.get("publish") is not None:
        out["publish"] = data["publish"]
    return out
