"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelBindingValueFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class AssetModelBindingValueFilter(TypedDict, closed=True):
    asset_model_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the asset model to filter data bindings by. Only data bindings referemncing this specific asset model are matched.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelBindingValueFilter) -> dict:
    out: dict = {}
    out["assetModelId"] = value["asset_model_id"]
    return out
