"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationOptInStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an association between resources and a SageMaker Capacity Reservation.</p>"""
CapacityReservationOptInStatus: TypeAlias = Literal[
    "Pending",
    "Active",
    "Inactive",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> CapacityReservationOptInStatus:
    return cast(CapacityReservationOptInStatus, data)
