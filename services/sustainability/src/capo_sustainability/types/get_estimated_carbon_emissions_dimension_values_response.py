"""Generated from Smithy shape ``com.amazonaws.sustainability#GetEstimatedCarbonEmissionsDimensionValuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sustainability.types.dimension_entry_list
    import capo_sustainability.types.next_token


class GetEstimatedCarbonEmissionsDimensionValuesResponse(TypedDict, closed=True):
    results: NotRequired[
        "capo_sustainability.types.dimension_entry_list.DimensionEntryList"
    ]
    """<p>The list of possible dimensions over which the emissions data is aggregated.</p>"""
    next_token: NotRequired["capo_sustainability.types.next_token.NextToken"]
    """<p>The pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEstimatedCarbonEmissionsDimensionValuesResponse:
    out: GetEstimatedCarbonEmissionsDimensionValuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_sustainability.types.dimension_entry_list

        out["results"] = (
            capo_sustainability.types.dimension_entry_list._deserialize_json(
                data["Results"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
