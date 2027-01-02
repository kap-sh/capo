"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ReservationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.reservation

ReservationsList: TypeAlias = list[
    "capo_redshift_serverless.types.reservation.Reservation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationsList:
    import capo_redshift_serverless.types.reservation

    out: ReservationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.reservation._deserialize_aws_json_1_1(item)
        )
    return out
