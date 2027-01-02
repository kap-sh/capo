"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DataBindingValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_property_binding_value
    import capo_iotsitewise.types.asset_property_binding_value


class DataBindingValue(TypedDict, closed=True):
    asset_model_property: NotRequired[
        "capo_iotsitewise.types.asset_model_property_binding_value.AssetModelPropertyBindingValue"
    ]
    asset_property: NotRequired[
        "capo_iotsitewise.types.asset_property_binding_value.AssetPropertyBindingValue"
    ]
    """<p>The asset property value used in the data binding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataBindingValue:
    out: DataBindingValue = {}  # type: ignore[typeddict-item]
    if data.get("assetModelProperty") is not None:
        import capo_iotsitewise.types.asset_model_property_binding_value

        out["asset_model_property"] = (
            capo_iotsitewise.types.asset_model_property_binding_value._deserialize_json(
                data["assetModelProperty"]
            )
        )
    if data.get("assetProperty") is not None:
        import capo_iotsitewise.types.asset_property_binding_value

        out["asset_property"] = (
            capo_iotsitewise.types.asset_property_binding_value._deserialize_json(
                data["assetProperty"]
            )
        )
    return out
