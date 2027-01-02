"""Generated from Smithy shape ``com.amazonaws.context#SqlQuery``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.sql_statement
    import capo_context.types.sql_table_reference_list


class SqlQuery(TypedDict, closed=True):
    statement: "capo_context.types.sql_statement.SqlStatement"
    """<p>One read-only SELECT or WITH statement, without a trailing <code>;</code>, in PostgreSQL-compatible SQL as the query engine parses it. Double-quote every identifier: unquoted identifiers are upper-cased and matching is case-sensitive. Reference each table by its quoted, fully qualified AWS Glue table ARN, for example <code>SELECT "order_id" FROM "arn:aws:glue:us-east-1:111122223333:table/db/orders" LIMIT 10</code>. At most 50,000 rows are returned whatever the statement's own LIMIT.</p>"""
    tables: "capo_context.types.sql_table_reference_list.SqlTableReferenceList"
    """<p>Every table the statement reads. The service does not parse the SQL to find tables, and the engine resolves only the tables listed here.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SqlQuery) -> dict:
    out: dict = {}
    out["statement"] = value["statement"]
    import capo_context.types.sql_table_reference_list

    out["tables"] = capo_context.types.sql_table_reference_list._serialize_cbor(
        value["tables"]
    )
    return out


def _redact_sensitive(value: SqlQuery) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "statement" in value:
        out["statement"] = "*** Sensitive Data Redacted ***"
    return out
