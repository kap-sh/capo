"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Datum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.datum_list
    import capo_iotsitewise.types.nullable_boolean
    import capo_iotsitewise.types.row
    import capo_iotsitewise.types.scalar_value


class Datum(TypedDict, closed=True):
    scalar_value: NotRequired["capo_iotsitewise.types.scalar_value.ScalarValue"]
    """<p>Indicates if the data point is a scalar value such as integer, string, double, or Boolean. </p>"""
    array_value: NotRequired["capo_iotsitewise.types.datum_list.DatumList"]
    """<p>Indicates if the data point is an array. </p>"""
    row_value: NotRequired["capo_iotsitewise.types.row.Row"]
    """<p>Indicates if the data point is a row.</p>"""
    null_value: NotRequired["capo_iotsitewise.types.nullable_boolean.NullableBoolean"]
    """<p>Indicates if the data point is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Datum:
    out: Datum = {}  # type: ignore[typeddict-item]
    if data.get("scalarValue") is not None:
        out["scalar_value"] = data["scalarValue"]
    if data.get("arrayValue") is not None:
        import capo_iotsitewise.types.datum_list

        out["array_value"] = capo_iotsitewise.types.datum_list._deserialize_json(
            data["arrayValue"]
        )
    if data.get("rowValue") is not None:
        import capo_iotsitewise.types.row

        out["row_value"] = capo_iotsitewise.types.row._deserialize_json(
            data["rowValue"]
        )
    if data.get("nullValue") is not None:
        out["null_value"] = data["nullValue"]
    return out
