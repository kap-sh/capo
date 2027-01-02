"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a SageMaker Capacity Reservation.</p>"""
CapacityReservationStatus: TypeAlias = Literal[
    "Scheduled",
    "Active",
    "Expired",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> CapacityReservationStatus:
    return cast(CapacityReservationStatus, data)
