"""Generated from Smithy shape ``com.amazonaws.groundstation#ListEphemeridesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_groundstation.types.ephemeris_status_list
    import capo_groundstation.types.ephemeris_type
    import capo_groundstation.types.pagination_max_results
    import capo_groundstation.types.pagination_token
    import capo_groundstation.types.uuid


class ListEphemeridesRequest(TypedDict, closed=True):
    satellite_id: NotRequired["capo_groundstation.types.uuid.Uuid"]
    """<p>The AWS Ground Station satellite ID to list ephemeris for.</p>"""
    ephemeris_type: NotRequired["capo_groundstation.types.ephemeris_type.EphemerisType"]
    """<p>Filter ephemerides by type. If not specified, all ephemeris types will be returned.</p>"""
    start_time: "datetime.datetime"
    """<p>The start time for the list operation in UTC. Returns ephemerides with expiration times within your specified time range.</p>"""
    end_time: "datetime.datetime"
    """<p>The end time for the list operation in UTC. Returns ephemerides with expiration times within your specified time range.</p>"""
    status_list: NotRequired[
        "capo_groundstation.types.ephemeris_status_list.EphemerisStatusList"
    ]
    """<p>The list of ephemeris status to return.</p>"""
    max_results: NotRequired[
        "capo_groundstation.types.pagination_max_results.PaginationMaxResults"
    ]
    """<p>Maximum number of ephemerides to return.</p>"""
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListEphemeridesRequest) -> dict:
    out: dict = {}
    if "satellite_id" in value:
        out["satelliteId"] = value["satellite_id"]
    if "ephemeris_type" in value:
        import capo_groundstation.types.ephemeris_type

        out["ephemerisType"] = capo_groundstation.types.ephemeris_type._serialize_json(
            value["ephemeris_type"]
        )
    import capo_groundstation.types._prelude.timestamp

    out["startTime"] = capo_groundstation.types._prelude.timestamp._serialize_json(
        value["start_time"]
    )
    import capo_groundstation.types._prelude.timestamp

    out["endTime"] = capo_groundstation.types._prelude.timestamp._serialize_json(
        value["end_time"]
    )
    if "status_list" in value:
        import capo_groundstation.types.ephemeris_status_list

        out["statusList"] = (
            capo_groundstation.types.ephemeris_status_list._serialize_json(
                value["status_list"]
            )
        )
    return out
