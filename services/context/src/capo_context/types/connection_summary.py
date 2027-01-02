"""Generated from Smithy shape ``com.amazonaws.context#ConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.connection_arn_string
    import capo_context.types.connection_id
    import capo_context.types.connection_status
    import capo_context.types.connection_type
    import capo_context.types.data_source_reference
    import capo_context.types.data_source_scope
    import capo_context.types.resource_name


class ConnectionSummary(TypedDict, closed=True):
    id: "capo_context.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""
    arn: NotRequired["capo_context.types.connection_arn_string.ConnectionArnString"]
    """<p>The ARN of the connection.</p>"""
    name: NotRequired["capo_context.types.resource_name.ResourceName"]
    """<p>The name of the connection.</p>"""
    type: NotRequired["capo_context.types.connection_type.ConnectionType"]
    """<p>The kind of external data source.</p> <p>Valid values:</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog, or an AWS Glue connection that fronts a federated AWS data source.</p> </li> <li> <p> <code>BEDROCK_KNOWLEDGE_BASE</code> - An Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATABRICKS</code> - A Databricks third-party catalog.</p> </li> <li> <p> <code>SNOWFLAKE</code> - A Snowflake third-party catalog.</p> </li> </ul>"""
    status: NotRequired["capo_context.types.connection_status.ConnectionStatus"]
    """<p>The status of the connection.</p> <p>Valid values:</p> <ul> <li> <p> <code>CREATING</code> - Validation or provisioning is in progress.</p> </li> <li> <p> <code>ACTIVE</code> - The data source is reachable and, for a third-party connection, AWS Glue has provisioned catalog synchronization. This does not mean a crawl has started or completed.</p> </li> <li> <p> <code>UPDATING</code> - The connection is being updated.</p> </li> <li> <p> <code>DELETING</code> - The connection is being deleted.</p> </li> <li> <p> <code>FAILED</code> - Validation or provisioning failed terminally.</p> </li> </ul>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the connection was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the connection was last updated.</p>"""
    data_source: NotRequired[
        "capo_context.types.data_source_reference.DataSourceReference"
    ]
    """<p>The connection's data source: its type and location ARN, in the same form as the <code>dataSource</code> that GetConnection returns.</p>"""
    scope: NotRequired["capo_context.types.data_source_scope.DataSourceScope"]
    """<p>The part of the data source that the connection ingests, in the same form as the <code>scope</code> that GetConnection returns. Absent or empty if the connection ingests the whole source.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ConnectionSummary:
    out: ConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_context.types.connection_type

        out["type"] = capo_context.types.connection_type._deserialize_cbor(data["type"])
    if data.get("status") is not None:
        import capo_context.types.connection_status

        out["status"] = capo_context.types.connection_status._deserialize_cbor(
            data["status"]
        )
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp._deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp._deserialize_cbor(
            data["updatedAt"]
        )
    if data.get("dataSource") is not None:
        import capo_context.types.data_source_reference

        out["data_source"] = capo_context.types.data_source_reference._deserialize_cbor(
            data["dataSource"]
        )
    if data.get("scope") is not None:
        import capo_context.types.data_source_scope

        out["scope"] = capo_context.types.data_source_scope._deserialize_cbor(
            data["scope"]
        )
    return out
