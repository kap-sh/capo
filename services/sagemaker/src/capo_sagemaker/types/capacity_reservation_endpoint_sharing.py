"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationEndpointSharing``."""

from typing import Literal, TypeAlias, cast

"""<p>Whether one endpoint or multiple endpoints can use an ML capacity reservation.</p>"""
CapacityReservationEndpointSharing: TypeAlias = Literal[
    "SingleEndpoint",
    "MultipleEndpoints",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationEndpointSharing) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CapacityReservationEndpointSharing:
    return cast(CapacityReservationEndpointSharing, data)
