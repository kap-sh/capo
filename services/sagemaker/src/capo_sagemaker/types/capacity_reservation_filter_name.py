"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilterName``."""

from typing import Literal, TypeAlias

"""<p>The name of a field to filter SageMaker Capacity Reservations on.</p>"""
CapacityReservationFilterName: TypeAlias = Literal["Status",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacityReservationFilterName) -> str:
    return value
