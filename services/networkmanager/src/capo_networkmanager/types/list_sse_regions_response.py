"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListSSERegionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.external_region_code_list
    import capo_networkmanager.types.next_token


class ListSSERegionsResponse(TypedDict, closed=True):
    regions: (
        "capo_networkmanager.types.external_region_code_list.ExternalRegionCodeList"
    )
    """<p>The Regions where the SSE provider is available.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSSERegionsResponse:
    out: ListSSERegionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Regions") is not None:
        import capo_networkmanager.types.external_region_code_list

        out["regions"] = (
            capo_networkmanager.types.external_region_code_list._deserialize_json(
                data["Regions"]
            )
        )
    else:
        out["regions"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
