"""Generated from Smithy shape ``com.amazonaws.context#CreateConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import capo_context.types.access_config
    import capo_context.types.acknowledgement_list
    import capo_context.types.client_token
    import capo_context.types.data_source_reference
    import capo_context.types.data_source_scope
    import capo_context.types.glue_connection_mapping_list
    import capo_context.types.ingestion_config
    import capo_context.types.resource_name
    import capo_context.types.sync_schedule
    import capo_context.types.tag_map


class CreateConnectionRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_context.types.client_token.ClientToken"]
    """<p>A client idempotency token. It is optional, so the AWS SDKs can generate it automatically and reuse it on retries. A retry with an identical request returns the original connection. A different request returns <code>ValidationException</code>. <code>acknowledgements</code>, <code>tags</code> and, once the connection is <code>ACTIVE</code>, <code>publish</code> are not compared with the original request. A create refused for a missing acknowledgement records no token.</p>"""
    name: "capo_context.types.resource_name.ResourceName"
    """<p>The name of the connection. Required. You can change it later with UpdateConnection. Starts with a letter and contains 3–63 ASCII letters, digits, and hyphens.</p>"""
    data_source: "capo_context.types.data_source_reference.DataSourceReference"
    """<p>The external data source that this connection binds to: its <code>type</code> and <code>location.arn</code>. The ARN must be in your account, except for <code>GLUE_DATA_CATALOG</code>, where it can name a catalog or an AWS Glue connection in another account.</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog ARN (<code>:catalog</code> or <code>:catalog/&lt;path&gt;</code>), or the ARN of an existing AWS Glue connection (<code>:connection/&lt;name&gt;</code>) for a federated AWS data source such as Amazon Redshift or Amazon RDS. The AWS Glue connection must be a unified connection (ConnectionSchemaVersion 2) in your partition and Region that you can read. You can't specify <code>scope</code> with an AWS Glue connection ARN. While AWS Glue is still validating the connection, the request fails with <code>ConflictException</code>. If its validation failed, the request fails with <code>AccessDeniedException</code>.</p> </li> <li> <p> <code>DATABRICKS</code> or <code>SNOWFLAKE</code> - The ARN of an existing AWS Glue connection whose AWS Glue ConnectionType matches <code>type</code>. AWS Context validates its Credential Broker settings, if present, and doesn't store them.</p> </li> </ul>"""
    scope: NotRequired["capo_context.types.data_source_scope.DataSourceScope"]
    """<p>Optional hierarchical subset of the data source to ingest. Absent means the whole source. A DATABRICKS scope names at most one <code>databricksCatalog</code>, and a SNOWFLAKE scope one <code>snowflakeDatabase</code>. A GLUE_DATA_CATALOG scope can select by service with a <code>glueService</code> segment (see <code>DataSourceScope</code>). An unknown service name, a repeated or misplaced <code>glueService</code> segment, a later level of another service, or <code>glueService</code> on another connection type returns ValidationException.</p>"""
    access_config: NotRequired["capo_context.types.access_config.AccessConfig"]
    """<p>The access configuration for the data source, which names the AWS Identity and Access Management (IAM) role for data access. Optional.</p> <p>For <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code>, <code>iamRole</code> is the IAM role that AWS Context assumes to read the source and the AWS Glue connections in <code>glueConnectionMappings</code>. If you omit <code>accessConfig</code> or set no variant, AWS Context reads them with your own credentials. This applies whether the source is in your account or another account. For a source in another account, AWS Context checks when it creates the connection that <code>iamRole</code> can read the source, and the request fails if it can't. A source in another account with no <code>iamRole</code> isn't checked when the connection is created. An <code>accessConfig</code> with no variant is stored as absent and is not returned on the connection.</p> <p>For <code>DATABRICKS</code> and <code>SNOWFLAKE</code>, AWS Glue reads the source with the <code>ROLE_ARN</code> of the AWS Glue connection in <code>dataSource</code>, not with <code>accessConfig</code>. For these types, <code>accessConfig</code> is reserved for other roles.</p>"""
    sync_schedule: NotRequired["capo_context.types.sync_schedule.SyncSchedule"]
    """<p>How often AWS Context re-syncs a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> source. If you omit it, the default is <code>DAILY</code>. Not accepted for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections. You can change it with UpdateConnection.</p>"""
    ingestion_config: "capo_context.types.ingestion_config.IngestionConfig"
    """<p>The ingestion configuration: the IAM role that a data producer (AWS Glue Data Catalog or Amazon Bedrock knowledge base) assumes to push data into this connection's agent contexts. It is separate from <code>accessConfig</code>, which names the role that AWS Context assumes to read the source. Required, because a connection can't ingest data without a role that its data producer can assume. You must have <code>iam:PassRole</code> permission to pass this role to the data producer, and the role must be in your account.</p>"""
    glue_connection_mappings: NotRequired[
        "capo_context.types.glue_connection_mapping_list.GlueConnectionMappingList"
    ]
    """<p>The AWS Glue connection to use for each <code>redshiftNamespace</code>, each <code>rdsInstance</code> and <code>rdsDatabase</code> pair, or each <code>snowflakeDatabase</code> in <code>scope</code>, keyed by <code>path</code>. Optional. You can specify 0–20 entries. The following rules apply:</p> <ul> <li> <p>Once an entry names a level, every resource of that level in <code>scope</code> needs an entry. While an entry names <code>rdsInstance</code>, every selector that names an <code>rdsInstance</code> must also name its <code>rdsDatabase</code>.</p> </li> <li> <p> <code>redshiftNamespace</code> and <code>rdsInstance</code> entries require <code>dataSource</code> to be an AWS Glue Data Catalog ARN. <code>accessConfig.iamRole</code> is optional.</p> </li> <li> <p> <code>snowflakeDatabase</code> entries require <code>dataSource</code> to be an AWS Glue connection ARN.</p> </li> <li> <p>While any entry is present, <code>scope</code> cannot contain a selector that names only a catalog or a <code>glueService</code>, because such a selector covers every resource of the catalog or service. Otherwise, a selector with a <code>glueService</code> segment follows these rules as it would without that segment. An entry's <code>path</code> never names <code>glueService</code>.</p> </li> <li> <p>A selector that names only <code>glueService</code> <code>REDSHIFT</code> or <code>RDS</code>, with no namespace or instance, cannot be combined with any entry. Such a connection reads only the service's metadata, and you cannot query its data.</p> </li> </ul>"""
    publish: NotRequired["bool"]
    """<p>Specifies whether to configure catalog synchronization and wait for it to be provisioned during this call. If you omit it, the default is <code>true</code>. For a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> connection, <code>false</code> validates only the AWS Glue connection. The connection is returned as <code>CREATING</code> with <code>subStatus</code> <code>GLUE_CONNECTION_VALIDATED</code>, and you publish it later by calling UpdateConnection with <code>publish</code> set to <code>true</code>. Ignored for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections, which have no sync job.</p>"""
    acknowledgements: NotRequired[
        "capo_context.types.acknowledgement_list.AcknowledgementList"
    ]
    """<p>The conditions that you acknowledge AWS Context can't honor. Specify <code>CUSTOMER_MANAGED_KEY</code> when the knowledge base is encrypted with an AWS KMS customer managed key and you accept that AWS Context stores the ingested data under AWS owned keys. If you omit it, creating a connection to such a knowledge base fails with <code>ValidationException</code>. An unknown or repeated value also fails with <code>ValidationException</code>.</p>"""
    tags: NotRequired["capo_context.types.tag_map.TagMap"]
    """<p>Tags to add to the connection when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new connection. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateConnectionRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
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
    if "acknowledgements" in value:
        import capo_context.types.acknowledgement_list

        out["acknowledgements"] = (
            capo_context.types.acknowledgement_list.serialize_cbor(
                value["acknowledgements"]
            )
        )
    if "tags" in value:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateConnectionRequest:
    out: CreateConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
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
        raise DeserializationError("CreateConnectionRequest.data_source required")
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
        raise DeserializationError("CreateConnectionRequest.ingestion_config required")
    if data.get("glueConnectionMappings") is not None:
        import capo_context.types.glue_connection_mapping_list

        out["glue_connection_mappings"] = (
            capo_context.types.glue_connection_mapping_list.deserialize_cbor(
                data["glueConnectionMappings"]
            )
        )
    if data.get("publish") is not None:
        out["publish"] = data["publish"]
    if data.get("acknowledgements") is not None:
        import capo_context.types.acknowledgement_list

        out["acknowledgements"] = (
            capo_context.types.acknowledgement_list.deserialize_cbor(
                data["acknowledgements"]
            )
        )
    if data.get("tags") is not None:
        import capo_context.types.tag_map

        out["tags"] = capo_context.types.tag_map.deserialize_cbor(data["tags"])
    return out
