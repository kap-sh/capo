"""Generated from Smithy shape ``com.amazonaws.context#ExecuteSqlRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agent_context_identifier
    import capo_context.types.connection_identifier
    import capo_context.types.sql_data_query


class ExecuteSqlRequest(TypedDict, closed=True):
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context that owns the connection, by ID or full ARN.</p>"""
    connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier"
    """<p>The connection to run against. Must be a GLUE_DATA_CATALOG connection linked to the agent context. Its access configuration (<code>accessConfig</code>) determines how AWS Context reads the tables.</p>"""
    query: "capo_context.types.sql_data_query.SqlDataQuery"
    """<p>The query to run: a SQL statement and the AWS Glue tables that it reads. For the SQL rules and limits, see <code>SqlQuery</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExecuteSqlRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["connectionId"] = value["connection_id"]
    import capo_context.types.sql_data_query

    out["query"] = capo_context.types.sql_data_query.serialize_cbor(value["query"])
    return out


def deserialize_cbor(data: dict) -> ExecuteSqlRequest:
    out: ExecuteSqlRequest = {}  # type: ignore[typeddict-item]
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    else:
        out["connection_id"] = ""
    if data.get("query") is not None:
        import capo_context.types.sql_data_query

        out["query"] = capo_context.types.sql_data_query.deserialize_cbor(data["query"])
    else:
        out["query"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(value: ExecuteSqlRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "query" in value:
        import capo_context.types.sql_data_query

        out["query"] = capo_context.types.sql_data_query.redact_sensitive(
            value["query"]
        )
    return out
