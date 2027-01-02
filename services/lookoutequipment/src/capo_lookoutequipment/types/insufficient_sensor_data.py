"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InsufficientSensorData``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lookoutequipment.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lookoutequipment.types.missing_complete_sensor_data
    import capo_lookoutequipment.types.sensors_with_short_date_range


class InsufficientSensorData(TypedDict, closed=True):
    missing_complete_sensor_data: "capo_lookoutequipment.types.missing_complete_sensor_data.MissingCompleteSensorData"
    """<p> Parameter that describes the total number of sensors that have data completely missing for it. </p>"""
    sensors_with_short_date_range: "capo_lookoutequipment.types.sensors_with_short_date_range.SensorsWithShortDateRange"
    """<p> Parameter that describes the total number of sensors that have a short date range of less than 14 days of data overall. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InsufficientSensorData:
    out: InsufficientSensorData = {}  # type: ignore[typeddict-item]
    if data.get("MissingCompleteSensorData") is not None:
        import capo_lookoutequipment.types.missing_complete_sensor_data

        out["missing_complete_sensor_data"] = (
            capo_lookoutequipment.types.missing_complete_sensor_data._deserialize_aws_json_1_0(
                data["MissingCompleteSensorData"]
            )
        )
    else:
        raise DeserializationError(
            "InsufficientSensorData.missing_complete_sensor_data required"
        )
    if data.get("SensorsWithShortDateRange") is not None:
        import capo_lookoutequipment.types.sensors_with_short_date_range

        out["sensors_with_short_date_range"] = (
            capo_lookoutequipment.types.sensors_with_short_date_range._deserialize_aws_json_1_0(
                data["SensorsWithShortDateRange"]
            )
        )
    else:
        raise DeserializationError(
            "InsufficientSensorData.sensors_with_short_date_range required"
        )
    return out
