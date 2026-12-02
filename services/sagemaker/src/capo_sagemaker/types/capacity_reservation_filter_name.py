"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>The name of a field to filter SageMaker Capacity Reservations on.</p>"""
CapacityReservationFilterName: TypeAlias = Literal["Status",]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CapacityReservationFilterName:
    return cast(CapacityReservationFilterName, data)
