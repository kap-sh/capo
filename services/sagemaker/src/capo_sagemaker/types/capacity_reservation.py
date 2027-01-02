"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_type


class CapacityReservation(TypedDict, closed=True):
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Capacity Reservation.</p>"""
    type: NotRequired[
        "capo_sagemaker.types.capacity_reservation_type.CapacityReservationType"
    ]
    """<p>The type of Capacity Reservation. Valid values are <code>ODCR</code> (On-Demand Capacity Reservation) or <code>CRG</code> (Capacity Reservation Group).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CapacityReservation:
    out: CapacityReservation = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Type") is not None:
        import capo_sagemaker.types.capacity_reservation_type

        out["type"] = (
            capo_sagemaker.types.capacity_reservation_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    return out
