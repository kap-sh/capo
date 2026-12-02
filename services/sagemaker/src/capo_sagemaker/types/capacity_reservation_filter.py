"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_filter_name
    import capo_sagemaker.types.capacity_reservation_filter_values


class CapacityReservationFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.capacity_reservation_filter_name.CapacityReservationFilterName"
    ]
    """<p>The name of the field to filter on. The only supported value is <code>Status</code>.</p>"""
    values: NotRequired[
        "capo_sagemaker.types.capacity_reservation_filter_values.CapacityReservationFilterValues"
    ]
    """<p>The values to match. For the <code>Status</code> filter, valid values are <code>Scheduled</code>, <code>Active</code>, and <code>Expired</code>. Values are case sensitive. You can specify up to 10 values.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_sagemaker.types.capacity_reservation_filter_name

        out["Name"] = (
            capo_sagemaker.types.capacity_reservation_filter_name.serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_sagemaker.types.capacity_reservation_filter_values

        out["Values"] = (
            capo_sagemaker.types.capacity_reservation_filter_values.serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CapacityReservationFilter:
    out: CapacityReservationFilter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_sagemaker.types.capacity_reservation_filter_name

        out["name"] = (
            capo_sagemaker.types.capacity_reservation_filter_name.deserialize_aws_json_1_1(
                data["Name"]
            )
        )
    if data.get("Values") is not None:
        import capo_sagemaker.types.capacity_reservation_filter_values

        out["values"] = (
            capo_sagemaker.types.capacity_reservation_filter_values.deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    return out
