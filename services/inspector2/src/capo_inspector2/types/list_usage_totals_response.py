"""Generated from Smithy shape ``com.amazonaws.inspector2#ListUsageTotalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.list_usage_totals_next_token
    import capo_inspector2.types.usage_total_list


class ListUsageTotalsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_inspector2.types.list_usage_totals_next_token.ListUsageTotalsNextToken"
    ]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""
    totals: NotRequired["capo_inspector2.types.usage_total_list.UsageTotalList"]
    """<p>An object with details on the total usage for the requested account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUsageTotalsResponse:
    out: ListUsageTotalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("totals") is not None:
        import capo_inspector2.types.usage_total_list

        out["totals"] = capo_inspector2.types.usage_total_list._deserialize_json(
            data["totals"]
        )
    return out
