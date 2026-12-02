"""Generated from Smithy shape ``com.amazonaws.context#SqlRow``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.sql_value_list


class SqlRow(TypedDict, closed=True):
    values: "capo_context.types.sql_value_list.SqlValueList"
    """<p>The row's values, one per column, in column order.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlRow) -> dict:
    out: dict = {}
    import capo_context.types.sql_value_list

    out["values"] = capo_context.types.sql_value_list.serialize_cbor(value["values"])
    return out


def deserialize_cbor(data: dict) -> SqlRow:
    out: SqlRow = {}  # type: ignore[typeddict-item]
    if data.get("values") is not None:
        import capo_context.types.sql_value_list

        out["values"] = capo_context.types.sql_value_list.deserialize_cbor(
            data["values"]
        )
    else:
        out["values"] = []
    return out


def redact_sensitive(value: SqlRow) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        out["values"] = "*** Sensitive Data Redacted ***"
    return out
