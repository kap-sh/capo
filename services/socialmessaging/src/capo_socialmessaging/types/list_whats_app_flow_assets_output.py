"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppFlowAssetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_flow_asset_list
    import capo_socialmessaging.types.next_token


class ListWhatsAppFlowAssetsOutput(TypedDict, closed=True):
    flow_assets: "capo_socialmessaging.types.meta_flow_asset_list.MetaFlowAssetList"
    """<p>A list of Flow assets with download URLs.</p>"""
    next_token: NotRequired["capo_socialmessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWhatsAppFlowAssetsOutput:
    out: ListWhatsAppFlowAssetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("flowAssets") is not None:
        import capo_socialmessaging.types.meta_flow_asset_list

        out["flow_assets"] = (
            capo_socialmessaging.types.meta_flow_asset_list._deserialize_json(
                data["flowAssets"]
            )
        )
    else:
        out["flow_assets"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
