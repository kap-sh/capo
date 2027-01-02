"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#MeasureValue``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.measure_value_type
    import capo_timestream_write.types.schema_name
    import capo_timestream_write.types.string_value2048


class MeasureValue(TypedDict, closed=True):
    name: "capo_timestream_write.types.schema_name.SchemaName"
    """<p> The name of the MeasureValue. </p> <p> For constraints on MeasureValue names, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/ts-limits.html#limits.naming"> Naming Constraints</a> in the Amazon Timestream Developer Guide.</p>"""
    value: "capo_timestream_write.types.string_value2048.StringValue2048"
    """<p> The value for the MeasureValue. For information, see <a href="https://docs.aws.amazon.com/timestream/latest/developerguide/writes.html#writes.data-types">Data types</a>.</p>"""
    type: "capo_timestream_write.types.measure_value_type.MeasureValueType"
    """<p>Contains the data type of the MeasureValue for the time-series data point.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MeasureValue) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Value"] = value["value"]
    import capo_timestream_write.types.measure_value_type

    out["Type"] = (
        capo_timestream_write.types.measure_value_type._serialize_aws_json_1_0(
            value["type"]
        )
    )
    return out
