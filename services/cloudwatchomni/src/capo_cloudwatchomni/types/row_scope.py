"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RowScope``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.row_scope_operator
    import capo_cloudwatchomni.types.row_scope_value_list


class RowScope(TypedDict, closed=True):
    field: "str"
    """The field (column) the allowlist applies to (e.g., "serviceName", "accountId")."""
    operator: "capo_cloudwatchomni.types.row_scope_operator.RowScopeOperator"
    """Match operator applied to this filter's values."""
    values: "capo_cloudwatchomni.types.row_scope_value_list.RowScopeValueList"
    """The values the field is matched against."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RowScope) -> dict:
    out: dict = {}
    out["field"] = value["field"]
    import capo_cloudwatchomni.types.row_scope_operator

    out["operator"] = capo_cloudwatchomni.types.row_scope_operator._serialize_cbor(
        value["operator"]
    )
    import capo_cloudwatchomni.types.row_scope_value_list

    out["values"] = capo_cloudwatchomni.types.row_scope_value_list._serialize_cbor(
        value["values"]
    )
    return out


def _deserialize_cbor(data: dict) -> RowScope:
    out: RowScope = {}  # type: ignore[typeddict-item]
    if data.get("field") is not None:
        out["field"] = data["field"]
    else:
        out["field"] = ""
    if data.get("operator") is not None:
        import capo_cloudwatchomni.types.row_scope_operator

        out["operator"] = (
            capo_cloudwatchomni.types.row_scope_operator._deserialize_cbor(
                data["operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_cloudwatchomni.types.row_scope_operator.RowScopeOperator", ""
        )
    if data.get("values") is not None:
        import capo_cloudwatchomni.types.row_scope_value_list

        out["values"] = (
            capo_cloudwatchomni.types.row_scope_value_list._deserialize_cbor(
                data["values"]
            )
        )
    else:
        out["values"] = []
    return out
