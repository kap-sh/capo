"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListReservationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.pagination_token
    import capo_redshift_serverless.types.reservations_list


class ListReservationsResponse(TypedDict, closed=True):
    reservations_list: (
        "capo_redshift_serverless.types.reservations_list.ReservationsList"
    )
    """<p>The serverless reservations returned by the request.</p>"""
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>The token to use when requesting the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListReservationsResponse:
    out: ListReservationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("reservationsList") is not None:
        import capo_redshift_serverless.types.reservations_list

        out["reservations_list"] = (
            capo_redshift_serverless.types.reservations_list._deserialize_aws_json_1_1(
                data["reservationsList"]
            )
        )
    else:
        out["reservations_list"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
