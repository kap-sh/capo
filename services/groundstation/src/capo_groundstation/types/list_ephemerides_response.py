"""Generated from Smithy shape ``com.amazonaws.groundstation#ListEphemeridesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.ephemerides_list
    import capo_groundstation.types.pagination_token


class ListEphemeridesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Pagination token.</p>"""
    ephemerides: NotRequired[
        "capo_groundstation.types.ephemerides_list.EphemeridesList"
    ]
    """<p>List of ephemerides.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEphemeridesResponse:
    out: ListEphemeridesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("ephemerides") is not None:
        import capo_groundstation.types.ephemerides_list

        out["ephemerides"] = (
            capo_groundstation.types.ephemerides_list._deserialize_json(
                data["ephemerides"]
            )
        )
    return out
