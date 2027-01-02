"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicyResourceSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes
    import capo_imagebuilder.types.tag_map


class LifecyclePolicyResourceSelection(TypedDict, closed=True):
    recipes: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes.LifecyclePolicyResourceSelectionRecipes"
    ]
    """<p>A list of recipes that are used as selection criteria for the output images that the lifecycle policy applies to.</p>"""
    tag_map: NotRequired["capo_imagebuilder.types.tag_map.TagMap"]
    """<p>A list of tags that are used as selection criteria for the Image Builder image resources that the lifecycle policy applies to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LifecyclePolicyResourceSelection) -> dict:
    out: dict = {}
    if "recipes" in value:
        import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes

        out["recipes"] = (
            capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes._serialize_json(
                value["recipes"]
            )
        )
    if "tag_map" in value:
        import capo_imagebuilder.types.tag_map

        out["tagMap"] = capo_imagebuilder.types.tag_map._serialize_json(
            value["tag_map"]
        )
    return out


def _deserialize_json(data: dict) -> LifecyclePolicyResourceSelection:
    out: LifecyclePolicyResourceSelection = {}  # type: ignore[typeddict-item]
    if data.get("recipes") is not None:
        import capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes

        out["recipes"] = (
            capo_imagebuilder.types.lifecycle_policy_resource_selection_recipes._deserialize_json(
                data["recipes"]
            )
        )
    if data.get("tagMap") is not None:
        import capo_imagebuilder.types.tag_map

        out["tag_map"] = capo_imagebuilder.types.tag_map._deserialize_json(
            data["tagMap"]
        )
    return out
