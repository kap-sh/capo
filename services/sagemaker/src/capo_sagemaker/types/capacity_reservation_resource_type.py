"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>A type of resource that uses instances from a SageMaker Capacity Reservation.</p>"""
CapacityReservationResourceType: TypeAlias = Literal[
    "HyperPodClusters",
    "Endpoints",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationResourceType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CapacityReservationResourceType:
    return cast(CapacityReservationResourceType, data)
