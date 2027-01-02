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
def _serialize_cbor(value: ExecuteSqlRequest) -> dict:
    out: dict = {}
    out["agentContextId"] = value["agent_context_id"]
    out["connectionId"] = value["connection_id"]
    import capo_context.types.sql_data_query

    out["query"] = capo_context.types.sql_data_query._serialize_cbor(value["query"])
    return out


def _redact_sensitive(value: ExecuteSqlRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "query" in value:
        import capo_context.types.sql_data_query

        out["query"] = capo_context.types.sql_data_query._redact_sensitive(
            value["query"]
        )
    return out
