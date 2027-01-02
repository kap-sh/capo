"""Generated from Smithy shape ``com.amazonaws.macie2#GetFindingStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_group_count


class GetFindingStatisticsResponse(TypedDict, closed=True):
    counts_by_group: NotRequired[
        "capo_macie2.types.__list_of_group_count.__listOfGroupCount"
    ]
    """<p>An array of objects, one for each group of findings that matches the filter criteria specified in the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingStatisticsResponse:
    out: GetFindingStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("countsByGroup") is not None:
        import capo_macie2.types.__list_of_group_count

        out["counts_by_group"] = (
            capo_macie2.types.__list_of_group_count._deserialize_json(
                data["countsByGroup"]
            )
        )
    return out
