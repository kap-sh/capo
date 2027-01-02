"""Generated from Smithy shape ``com.amazonaws.account#ListRegionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.region_opt_list


class ListRegionsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>If there is more data to be returned, this will be populated. It should be passed into the <code>next-token</code> request parameter of <code>list-regions</code>.</p>"""
    regions: NotRequired["capo_account.types.region_opt_list.RegionOptList"]
    """<p>This is a list of Regions for a given account, or if the filtered parameter was used, a list of Regions that match the filter criteria set in the <code>filter</code> parameter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRegionsResponse:
    out: ListRegionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Regions") is not None:
        import capo_account.types.region_opt_list

        out["regions"] = capo_account.types.region_opt_list._deserialize_json(
            data["Regions"]
        )
    return out
