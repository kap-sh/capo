"""Generated from Smithy shape ``com.amazonaws.quicksight#ImageInteractionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.image_menu_option


class ImageInteractionOptions(TypedDict, closed=True):
    image_menu_option: NotRequired[
        "capo_quicksight.types.image_menu_option.ImageMenuOption"
    ]
    """<p>The menu options for the image.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImageInteractionOptions) -> dict:
    out: dict = {}
    if "image_menu_option" in value:
        import capo_quicksight.types.image_menu_option

        out["ImageMenuOption"] = (
            capo_quicksight.types.image_menu_option._serialize_json(
                value["image_menu_option"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ImageInteractionOptions:
    out: ImageInteractionOptions = {}  # type: ignore[typeddict-item]
    if data.get("ImageMenuOption") is not None:
        import capo_quicksight.types.image_menu_option

        out["image_menu_option"] = (
            capo_quicksight.types.image_menu_option._deserialize_json(
                data["ImageMenuOption"]
            )
        )
    return out
