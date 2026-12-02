"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ArraySetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.non_negative_integer
    import capo_cloudextensions.types.setting_definition


class ArraySetting(TypedDict, closed=True):
    min_length: NotRequired[
        "capo_cloudextensions.types.non_negative_integer.NonNegativeInteger"
    ]
    """The fewest items the array may hold."""
    max_length: NotRequired[
        "capo_cloudextensions.types.non_negative_integer.NonNegativeInteger"
    ]
    """The most items the array may hold, between 1 and 100. Must be at least minLength."""
    item_definition: "capo_cloudextensions.types.setting_definition.SettingDefinition"
    """The definition for each element in the array."""


# --- restJson1 ser/de ---
def serialize_json(value: ArraySetting) -> dict:
    out: dict = {}
    if "min_length" in value:
        out["minLength"] = value["min_length"]
    if "max_length" in value:
        out["maxLength"] = value["max_length"]
    import capo_cloudextensions.types.setting_definition

    out["itemDefinition"] = (
        capo_cloudextensions.types.setting_definition.serialize_json(
            value["item_definition"]
        )
    )
    return out


def deserialize_json(data: dict) -> ArraySetting:
    out: ArraySetting = {}  # type: ignore[typeddict-item]
    if data.get("minLength") is not None:
        out["min_length"] = data["minLength"]
    if data.get("maxLength") is not None:
        out["max_length"] = data["maxLength"]
    if data.get("itemDefinition") is not None:
        import capo_cloudextensions.types.setting_definition

        out["item_definition"] = (
            capo_cloudextensions.types.setting_definition.deserialize_json(
                data["itemDefinition"]
            )
        )
    else:
        out["item_definition"] = {"$unknown": {"name": ""}}
    return out
