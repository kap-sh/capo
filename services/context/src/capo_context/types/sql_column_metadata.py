"""Generated from Smithy shape ``com.amazonaws.context#SqlColumnMetadata``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.sql_column_name
    import capo_context.types.sql_time_zone
    import capo_context.types.sql_type
    import capo_context.types.sql_type_name


class SqlColumnMetadata(TypedDict, closed=True):
    name: "capo_context.types.sql_column_name.SqlColumnName"
    """<p>The column name or alias as the engine reports it. Not unique: <code>SELECT a.id, b.id</code> returns two <code>id</code> columns.</p>"""
    type: "capo_context.types.sql_type.SqlType"
    """<p>The column's portable SQL type. It fixes which <code>SqlValue</code> member the column's values use.</p>"""
    type_name: "capo_context.types.sql_type_name.SqlTypeName"
    """<p>The engine's own type, for example <code>Timestamp(MICROSECOND, UTC)</code> or <code>Decimal(12, 2, 128)</code>.</p>"""
    nullable: "bool"
    """<p>Specifies whether the column can hold NULL.</p>"""
    precision: NotRequired["int"]
    """<p>DECIMAL: total digits. TIME and TIMESTAMP: fractional-second digits.</p>"""
    scale: NotRequired["int"]
    """<p>DECIMAL: digits after the decimal point.</p>"""
    time_zone: NotRequired["capo_context.types.sql_time_zone.SqlTimeZone"]
    """<p>TIMESTAMP only: set when the engine stores an instant, for example <code>UTC</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlColumnMetadata) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_context.types.sql_type

    out["type"] = capo_context.types.sql_type.serialize_cbor(value["type"])
    out["typeName"] = value["type_name"]
    out["nullable"] = value["nullable"]
    if "precision" in value:
        out["precision"] = value["precision"]
    if "scale" in value:
        out["scale"] = value["scale"]
    if "time_zone" in value:
        out["timeZone"] = value["time_zone"]
    return out


def deserialize_cbor(data: dict) -> SqlColumnMetadata:
    out: SqlColumnMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("type") is not None:
        import capo_context.types.sql_type

        out["type"] = capo_context.types.sql_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_context.types.sql_type.SqlType", "")
    if data.get("typeName") is not None:
        out["type_name"] = data["typeName"]
    else:
        out["type_name"] = ""
    if data.get("nullable") is not None:
        out["nullable"] = data["nullable"]
    else:
        out["nullable"] = False
    if data.get("precision") is not None:
        out["precision"] = data["precision"]
    if data.get("scale") is not None:
        out["scale"] = data["scale"]
    if data.get("timeZone") is not None:
        out["time_zone"] = data["timeZone"]
    return out


def redact_sensitive(value: SqlColumnMetadata) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
