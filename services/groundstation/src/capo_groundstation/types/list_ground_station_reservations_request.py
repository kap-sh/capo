"""Generated from Smithy shape ``com.amazonaws.groundstation#ListGroundStationReservationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_groundstation.types.ground_station_name
    import capo_groundstation.types.pagination_max_results
    import capo_groundstation.types.pagination_token
    import capo_groundstation.types.reservation_type_filter_list


class ListGroundStationReservationsRequest(TypedDict, closed=True):
    ground_station_id: "capo_groundstation.types.ground_station_name.GroundStationName"
    """<p>ID of a ground station.</p>"""
    start_time: "datetime.datetime"
    """<p>Start time of the reservation window in UTC.</p>"""
    end_time: "datetime.datetime"
    """<p>End time of the reservation window in UTC.</p>"""
    reservation_types: NotRequired[
        "capo_groundstation.types.reservation_type_filter_list.ReservationTypeFilterList"
    ]
    """<p>Types of reservations to filter by.</p>"""
    max_results: NotRequired[
        "capo_groundstation.types.pagination_max_results.PaginationMaxResults"
    ]
    """<p>Maximum number of ground station reservations returned.</p>"""
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token returned in the request of a previous <code>ListGroundStationReservations</code> call. Used to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListGroundStationReservationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListGroundStationReservationsRequest:
    out: ListGroundStationReservationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("groundStationId") is not None:
        out["ground_station_id"] = data["groundStationId"]
    else:
        out["ground_station_id"] = ""
    if data.get("startTime") is not None:
        import datetime

        out["start_time"] = datetime.datetime.fromtimestamp(
            float(data["startTime"]), tz=datetime.timezone.utc
        )
    else:
        import datetime

        out["start_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endTime") is not None:
        import datetime

        out["end_time"] = datetime.datetime.fromtimestamp(
            float(data["endTime"]), tz=datetime.timezone.utc
        )
    else:
        import datetime

        out["end_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("reservationTypes") is not None:
        import capo_groundstation.types.reservation_type_filter_list

        out["reservation_types"] = (
            capo_groundstation.types.reservation_type_filter_list.deserialize_json(
                data["reservationTypes"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
