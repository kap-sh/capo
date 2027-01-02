"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#SensorStatisticsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.boolean
    import capo_lookoutequipment.types.categorical_values
    import capo_lookoutequipment.types.component_name
    import capo_lookoutequipment.types.count_percent
    import capo_lookoutequipment.types.large_timestamp_gaps
    import capo_lookoutequipment.types.monotonic_values
    import capo_lookoutequipment.types.multiple_operating_modes
    import capo_lookoutequipment.types.sensor_name
    import capo_lookoutequipment.types.timestamp


class SensorStatisticsSummary(TypedDict, closed=True):
    component_name: NotRequired[
        "capo_lookoutequipment.types.component_name.ComponentName"
    ]
    """<p> Name of the component to which the particular sensor belongs for which the statistics belong to. </p>"""
    sensor_name: NotRequired["capo_lookoutequipment.types.sensor_name.SensorName"]
    """<p> Name of the sensor that the statistics belong to. </p>"""
    data_exists: "capo_lookoutequipment.types.boolean.Boolean"
    """<p> Parameter that indicates whether data exists for the sensor that the statistics belong to. </p>"""
    missing_values: NotRequired[
        "capo_lookoutequipment.types.count_percent.CountPercent"
    ]
    """<p> Parameter that describes the total number of, and percentage of, values that are missing for the sensor that the statistics belong to. </p>"""
    invalid_values: NotRequired[
        "capo_lookoutequipment.types.count_percent.CountPercent"
    ]
    """<p> Parameter that describes the total number of, and percentage of, values that are invalid for the sensor that the statistics belong to. </p>"""
    invalid_date_entries: NotRequired[
        "capo_lookoutequipment.types.count_percent.CountPercent"
    ]
    """<p> Parameter that describes the total number of invalid date entries associated with the sensor that the statistics belong to. </p>"""
    duplicate_timestamps: NotRequired[
        "capo_lookoutequipment.types.count_percent.CountPercent"
    ]
    """<p> Parameter that describes the total number of duplicate timestamp records associated with the sensor that the statistics belong to. </p>"""
    categorical_values: NotRequired[
        "capo_lookoutequipment.types.categorical_values.CategoricalValues"
    ]
    """<p> Parameter that describes potential risk about whether data associated with the sensor is categorical. </p>"""
    multiple_operating_modes: NotRequired[
        "capo_lookoutequipment.types.multiple_operating_modes.MultipleOperatingModes"
    ]
    """<p> Parameter that describes potential risk about whether data associated with the sensor has more than one operating mode. </p>"""
    large_timestamp_gaps: NotRequired[
        "capo_lookoutequipment.types.large_timestamp_gaps.LargeTimestampGaps"
    ]
    """<p> Parameter that describes potential risk about whether data associated with the sensor contains one or more large gaps between consecutive timestamps. </p>"""
    monotonic_values: NotRequired[
        "capo_lookoutequipment.types.monotonic_values.MonotonicValues"
    ]
    """<p> Parameter that describes potential risk about whether data associated with the sensor is mostly monotonic. </p>"""
    data_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the time reference to indicate the beginning of valid data associated with the sensor that the statistics belong to. </p>"""
    data_end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the time reference to indicate the end of valid data associated with the sensor that the statistics belong to. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SensorStatisticsSummary:
    out: SensorStatisticsSummary = {}  # type: ignore[typeddict-item]
    if data.get("ComponentName") is not None:
        out["component_name"] = data["ComponentName"]
    if data.get("SensorName") is not None:
        out["sensor_name"] = data["SensorName"]
    if data.get("DataExists") is not None:
        out["data_exists"] = data["DataExists"]
    else:
        out["data_exists"] = False
    if data.get("MissingValues") is not None:
        import capo_lookoutequipment.types.count_percent

        out["missing_values"] = (
            capo_lookoutequipment.types.count_percent._deserialize_aws_json_1_0(
                data["MissingValues"]
            )
        )
    if data.get("InvalidValues") is not None:
        import capo_lookoutequipment.types.count_percent

        out["invalid_values"] = (
            capo_lookoutequipment.types.count_percent._deserialize_aws_json_1_0(
                data["InvalidValues"]
            )
        )
    if data.get("InvalidDateEntries") is not None:
        import capo_lookoutequipment.types.count_percent

        out["invalid_date_entries"] = (
            capo_lookoutequipment.types.count_percent._deserialize_aws_json_1_0(
                data["InvalidDateEntries"]
            )
        )
    if data.get("DuplicateTimestamps") is not None:
        import capo_lookoutequipment.types.count_percent

        out["duplicate_timestamps"] = (
            capo_lookoutequipment.types.count_percent._deserialize_aws_json_1_0(
                data["DuplicateTimestamps"]
            )
        )
    if data.get("CategoricalValues") is not None:
        import capo_lookoutequipment.types.categorical_values

        out["categorical_values"] = (
            capo_lookoutequipment.types.categorical_values._deserialize_aws_json_1_0(
                data["CategoricalValues"]
            )
        )
    if data.get("MultipleOperatingModes") is not None:
        import capo_lookoutequipment.types.multiple_operating_modes

        out["multiple_operating_modes"] = (
            capo_lookoutequipment.types.multiple_operating_modes._deserialize_aws_json_1_0(
                data["MultipleOperatingModes"]
            )
        )
    if data.get("LargeTimestampGaps") is not None:
        import capo_lookoutequipment.types.large_timestamp_gaps

        out["large_timestamp_gaps"] = (
            capo_lookoutequipment.types.large_timestamp_gaps._deserialize_aws_json_1_0(
                data["LargeTimestampGaps"]
            )
        )
    if data.get("MonotonicValues") is not None:
        import capo_lookoutequipment.types.monotonic_values

        out["monotonic_values"] = (
            capo_lookoutequipment.types.monotonic_values._deserialize_aws_json_1_0(
                data["MonotonicValues"]
            )
        )
    if data.get("DataStartTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["data_start_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["DataStartTime"]
            )
        )
    if data.get("DataEndTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["data_end_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["DataEndTime"]
            )
        )
    return out
