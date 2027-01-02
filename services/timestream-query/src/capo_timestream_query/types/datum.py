"""Generated from Smithy shape ``com.amazonaws.timestreamquery#Datum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.datum_list
    import capo_timestream_query.types.nullable_boolean
    import capo_timestream_query.types.row
    import capo_timestream_query.types.scalar_value
    import capo_timestream_query.types.time_series_data_point_list


class Datum(TypedDict, closed=True):
    scalar_value: NotRequired["capo_timestream_query.types.scalar_value.ScalarValue"]
    """<p> Indicates if the data point is a scalar value such as integer, string, double, or Boolean. </p>"""
    time_series_value: NotRequired[
        "capo_timestream_query.types.time_series_data_point_list.TimeSeriesDataPointList"
    ]
    """<p> Indicates if the data point is a timeseries data type. </p>"""
    array_value: NotRequired["capo_timestream_query.types.datum_list.DatumList"]
    """<p> Indicates if the data point is an array. </p>"""
    row_value: NotRequired["capo_timestream_query.types.row.Row"]
    """<p> Indicates if the data point is a row. </p>"""
    null_value: NotRequired[
        "capo_timestream_query.types.nullable_boolean.NullableBoolean"
    ]
    """<p> Indicates if the data point is null. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Datum:
    out: Datum = {}  # type: ignore[typeddict-item]
    if data.get("ScalarValue") is not None:
        out["scalar_value"] = data["ScalarValue"]
    if data.get("TimeSeriesValue") is not None:
        import capo_timestream_query.types.time_series_data_point_list

        out["time_series_value"] = (
            capo_timestream_query.types.time_series_data_point_list._deserialize_aws_json_1_0(
                data["TimeSeriesValue"]
            )
        )
    if data.get("ArrayValue") is not None:
        import capo_timestream_query.types.datum_list

        out["array_value"] = (
            capo_timestream_query.types.datum_list._deserialize_aws_json_1_0(
                data["ArrayValue"]
            )
        )
    if data.get("RowValue") is not None:
        import capo_timestream_query.types.row

        out["row_value"] = capo_timestream_query.types.row._deserialize_aws_json_1_0(
            data["RowValue"]
        )
    if data.get("NullValue") is not None:
        out["null_value"] = data["NullValue"]
    return out
