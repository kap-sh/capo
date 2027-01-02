"""Generated from Smithy shape ``com.amazonaws.mediatailor#GetChannelScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_schedule_entry
    import capo_mediatailor.types.__string


class GetChannelScheduleResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mediatailor.types.__list_of_schedule_entry.__listOfScheduleEntry"
    ]
    """<p>A list of schedule entries for the channel.</p>"""
    next_token: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>Pagination token returned by the list request when results exceed the maximum allowed. Use the token to fetch the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChannelScheduleResponse:
    out: GetChannelScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_mediatailor.types.__list_of_schedule_entry

        out["items"] = (
            capo_mediatailor.types.__list_of_schedule_entry._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
