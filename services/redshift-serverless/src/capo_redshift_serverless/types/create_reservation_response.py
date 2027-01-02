"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#CreateReservationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.reservation


class CreateReservationResponse(TypedDict, closed=True):
    reservation: NotRequired["capo_redshift_serverless.types.reservation.Reservation"]
    """<p>The reservation object that the <code>CreateReservation</code> action created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateReservationResponse:
    out: CreateReservationResponse = {}  # type: ignore[typeddict-item]
    if data.get("reservation") is not None:
        import capo_redshift_serverless.types.reservation

        out["reservation"] = (
            capo_redshift_serverless.types.reservation._deserialize_aws_json_1_1(
                data["reservation"]
            )
        )
    return out
