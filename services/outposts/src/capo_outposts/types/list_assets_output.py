"""Generated from Smithy shape ``com.amazonaws.outposts#ListAssetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_list_definition
    import capo_outposts.types.token


class ListAssetsOutput(TypedDict, closed=True):
    assets: NotRequired["capo_outposts.types.asset_list_definition.AssetListDefinition"]
    """<p>Information about the hardware assets.</p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetsOutput:
    out: ListAssetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Assets") is not None:
        import capo_outposts.types.asset_list_definition

        out["assets"] = capo_outposts.types.asset_list_definition._deserialize_json(
            data["Assets"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
