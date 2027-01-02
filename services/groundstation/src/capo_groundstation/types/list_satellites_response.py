"""Generated from Smithy shape ``com.amazonaws.groundstation#ListSatellitesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.pagination_token
    import capo_groundstation.types.satellite_list


class ListSatellitesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token that can be supplied in the next call to get the next page of satellites.</p>"""
    satellites: NotRequired["capo_groundstation.types.satellite_list.SatelliteList"]
    """<p>List of satellites.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSatellitesResponse:
    out: ListSatellitesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("satellites") is not None:
        import capo_groundstation.types.satellite_list

        out["satellites"] = capo_groundstation.types.satellite_list._deserialize_json(
            data["satellites"]
        )
    return out
