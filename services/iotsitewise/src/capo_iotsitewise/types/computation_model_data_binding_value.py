"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelDataBindingValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_property_binding_value
    import capo_iotsitewise.types.asset_property_binding_value
    import capo_iotsitewise.types.binding_value_list


class ComputationModelDataBindingValue(TypedDict, closed=True):
    asset_model_property: NotRequired[
        "capo_iotsitewise.types.asset_model_property_binding_value.AssetModelPropertyBindingValue"
    ]
    """<p>Specifies an asset model property data binding value.</p>"""
    asset_property: NotRequired[
        "capo_iotsitewise.types.asset_property_binding_value.AssetPropertyBindingValue"
    ]
    """<p>The asset property value used for computation model data binding.</p>"""
    list: NotRequired["capo_iotsitewise.types.binding_value_list.BindingValueList"]
    """<p>Specifies a list of data binding value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ComputationModelDataBindingValue) -> dict:
    out: dict = {}
    if "asset_model_property" in value:
        import capo_iotsitewise.types.asset_model_property_binding_value

        out["assetModelProperty"] = (
            capo_iotsitewise.types.asset_model_property_binding_value._serialize_json(
                value["asset_model_property"]
            )
        )
    if "asset_property" in value:
        import capo_iotsitewise.types.asset_property_binding_value

        out["assetProperty"] = (
            capo_iotsitewise.types.asset_property_binding_value._serialize_json(
                value["asset_property"]
            )
        )
    if "list" in value:
        import capo_iotsitewise.types.binding_value_list

        out["list"] = capo_iotsitewise.types.binding_value_list._serialize_json(
            value["list"]
        )
    return out


def _deserialize_json(data: dict) -> ComputationModelDataBindingValue:
    out: ComputationModelDataBindingValue = {}  # type: ignore[typeddict-item]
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
    if data.get("list") is not None:
        import capo_iotsitewise.types.binding_value_list

        out["list"] = capo_iotsitewise.types.binding_value_list._deserialize_json(
            data["list"]
        )
    return out
