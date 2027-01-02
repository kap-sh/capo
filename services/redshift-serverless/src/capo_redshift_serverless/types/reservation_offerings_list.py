"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ReservationOfferingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.reservation_offering

ReservationOfferingsList: TypeAlias = list[
    "capo_redshift_serverless.types.reservation_offering.ReservationOffering"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservationOfferingsList:
    import capo_redshift_serverless.types.reservation_offering

    out: ReservationOfferingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.reservation_offering._deserialize_aws_json_1_1(
                item
            )
        )
    return out
