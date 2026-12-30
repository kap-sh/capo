"""Generated from Smithy shape ``com.amazonaws.outposts#LineItemAssetInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.line_item_asset_information

LineItemAssetInformationList: TypeAlias = list[
    "capo_outposts.types.line_item_asset_information.LineItemAssetInformation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LineItemAssetInformationList:
    import capo_outposts.types.line_item_asset_information

    out: LineItemAssetInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_outposts.types.line_item_asset_information.deserialize_json(item)
        )
    return out
