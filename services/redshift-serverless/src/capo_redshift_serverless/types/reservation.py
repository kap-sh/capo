"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#Reservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_redshift_serverless.types.capacity
    import capo_redshift_serverless.types.reservation_arn
    import capo_redshift_serverless.types.reservation_id
    import capo_redshift_serverless.types.reservation_offering
    import capo_redshift_serverless.types.status


class Reservation(TypedDict, closed=True):
    reservation_id: NotRequired[
        "capo_redshift_serverless.types.reservation_id.ReservationId"
    ]
    """<p>The identifier that uniquely identifies the serverless reservation.</p>"""
    reservation_arn: NotRequired[
        "capo_redshift_serverless.types.reservation_arn.ReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the serverless reservation.</p>"""
    start_date: NotRequired["datetime.datetime"]
    """<p>The start date for the serverless reservation. This is the date you created the reservation.</p>"""
    end_date: NotRequired["datetime.datetime"]
    """<p>The end date for the serverless reservation. This date is one year after the start date that you specify.</p>"""
    capacity: "capo_redshift_serverless.types.capacity.Capacity"
    """<p>The number of Redshift Processing Units (RPUs) to reserve.</p>"""
    offering: NotRequired[
        "capo_redshift_serverless.types.reservation_offering.ReservationOffering"
    ]
    """<p>The type of offering for the reservation. The offering class determines the payment schedule for the reservation.</p>"""
    status: NotRequired["capo_redshift_serverless.types.status.Status"]
    """<p>The status of the reservation. Possible values include the following:</p> <ul> <li> <p> <code>payment-pending</code> </p> </li> <li> <p> <code>active</code> </p> </li> <li> <p> <code>payment-failed</code> </p> </li> <li> <p> <code>retired</code> </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Reservation:
    out: Reservation = {}  # type: ignore[typeddict-item]
    if data.get("reservationId") is not None:
        out["reservation_id"] = data["reservationId"]
    if data.get("reservationArn") is not None:
        out["reservation_arn"] = data["reservationArn"]
    if data.get("startDate") is not None:
        import datetime

        out["start_date"] = datetime.datetime.fromisoformat(
            data["startDate"].replace("Z", "+00:00")
        )
    if data.get("endDate") is not None:
        import datetime

        out["end_date"] = datetime.datetime.fromisoformat(
            data["endDate"].replace("Z", "+00:00")
        )
    if data.get("capacity") is not None:
        out["capacity"] = data["capacity"]
    else:
        out["capacity"] = 0
    if data.get("offering") is not None:
        import capo_redshift_serverless.types.reservation_offering

        out["offering"] = (
            capo_redshift_serverless.types.reservation_offering._deserialize_aws_json_1_1(
                data["offering"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
