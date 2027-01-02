"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ListAssetPropertiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_summaries
    import capo_iotsitewise.types.next_token


class ListAssetPropertiesResponse(TypedDict, closed=True):
    asset_property_summaries: (
        "capo_iotsitewise.types.asset_property_summaries.AssetPropertySummaries"
    )
    """<p>A list that summarizes the properties associated with the specified asset.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.next_token.NextToken"]
    """<p>The token for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetPropertiesResponse:
    out: ListAssetPropertiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("assetPropertySummaries") is not None:
        import capo_iotsitewise.types.asset_property_summaries

        out["asset_property_summaries"] = (
            capo_iotsitewise.types.asset_property_summaries._deserialize_json(
                data["assetPropertySummaries"]
            )
        )
    else:
        out["asset_property_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
