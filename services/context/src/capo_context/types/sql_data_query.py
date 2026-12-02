"""Generated from Smithy shape ``com.amazonaws.context#SqlDataQuery``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.sql_query


class SqlDataQuerySqlMember(TypedDict, closed=True):
    sql: "capo_context.types.sql_query.SqlQuery"


SqlDataQuery: TypeAlias = SqlDataQuerySqlMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlDataQuery) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SqlDataQuery: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sql" in value:
        import capo_context.types.sql_query

        return {"sql": capo_context.types.sql_query.serialize_cbor(value["sql"])}
    else:
        raise SerializationError("SqlDataQuery: no variant present")


def deserialize_cbor(data: dict) -> SqlDataQuery:
    if data.get("sql") is not None:
        import capo_context.types.sql_query

        return {"sql": capo_context.types.sql_query.deserialize_cbor(data["sql"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SqlDataQuery: no recognized variant key")


def redact_sensitive(value: SqlDataQuery) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sql" in value:
        import capo_context.types.sql_query

        out["sql"] = capo_context.types.sql_query.redact_sensitive(value["sql"])
    return out
