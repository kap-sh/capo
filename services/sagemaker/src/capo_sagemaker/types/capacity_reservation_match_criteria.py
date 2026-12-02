"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationMatchCriteria``."""

from typing import Literal, TypeAlias, cast

"""<p>How endpoints match an ML capacity reservation.</p>"""
CapacityReservationMatchCriteria: TypeAlias = Literal[
    "Open",
    "Targeted",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationMatchCriteria) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> CapacityReservationMatchCriteria:
    return cast(CapacityReservationMatchCriteria, data)
