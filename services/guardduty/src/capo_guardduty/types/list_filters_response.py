"""Generated from Smithy shape ``com.amazonaws.guardduty#ListFiltersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.filter_names
    import capo_guardduty.types.string


class ListFiltersResponse(TypedDict, closed=True):
    filter_names: NotRequired["capo_guardduty.types.filter_names.FilterNames"]
    """<p>A list of filter names.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFiltersResponse:
    out: ListFiltersResponse = {}  # type: ignore[typeddict-item]
    if data.get("filterNames") is not None:
        import capo_guardduty.types.filter_names

        out["filter_names"] = capo_guardduty.types.filter_names._deserialize_json(
            data["filterNames"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
