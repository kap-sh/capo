"""Generated from Smithy shape ``com.amazonaws.context#ExecuteSqlResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.sql_column_metadata_list
    import capo_context.types.sql_row_list


class ExecuteSqlResponse(TypedDict, closed=True):
    column_metadata: "capo_context.types.sql_column_metadata_list.SqlColumnMetadataList"
    """<p>One entry per result column, in result order. <code>rows[i].values[j]</code> is the value of <code>columnMetadata[j]</code>.</p>"""
    rows: "capo_context.types.sql_row_list.SqlRowList"
    """<p>The result rows, in result order. Each row holds a positional list of typed values, one per column.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExecuteSqlResponse) -> dict:
    out: dict = {}
    import capo_context.types.sql_column_metadata_list

    out["columnMetadata"] = capo_context.types.sql_column_metadata_list.serialize_cbor(
        value["column_metadata"]
    )
    import capo_context.types.sql_row_list

    out["rows"] = capo_context.types.sql_row_list.serialize_cbor(value["rows"])
    return out


def deserialize_cbor(data: dict) -> ExecuteSqlResponse:
    out: ExecuteSqlResponse = {}  # type: ignore[typeddict-item]
    if data.get("columnMetadata") is not None:
        import capo_context.types.sql_column_metadata_list

        out["column_metadata"] = (
            capo_context.types.sql_column_metadata_list.deserialize_cbor(
                data["columnMetadata"]
            )
        )
    else:
        out["column_metadata"] = []
    if data.get("rows") is not None:
        import capo_context.types.sql_row_list

        out["rows"] = capo_context.types.sql_row_list.deserialize_cbor(data["rows"])
    else:
        out["rows"] = []
    return out


def redact_sensitive(value: ExecuteSqlResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "column_metadata" in value:
        import capo_context.types.sql_column_metadata_list

        out["column_metadata"] = (
            capo_context.types.sql_column_metadata_list.redact_sensitive(
                value["column_metadata"]
            )
        )
    if "rows" in value:
        out["rows"] = "*** Sensitive Data Redacted ***"
    return out
