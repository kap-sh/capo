"""Generated from Smithy shape ``com.amazonaws.quicksight#VisualInteractionOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.context_menu_option
    import capo_quicksight.types.visual_menu_option


class VisualInteractionOptions(TypedDict, closed=True):
    visual_menu_option: NotRequired[
        "capo_quicksight.types.visual_menu_option.VisualMenuOption"
    ]
    """<p>The on-visual menu options for a visual.</p>"""
    context_menu_option: NotRequired[
        "capo_quicksight.types.context_menu_option.ContextMenuOption"
    ]
    """<p>The context menu options for a visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VisualInteractionOptions) -> dict:
    out: dict = {}
    if "visual_menu_option" in value:
        import capo_quicksight.types.visual_menu_option

        out["VisualMenuOption"] = (
            capo_quicksight.types.visual_menu_option._serialize_json(
                value["visual_menu_option"]
            )
        )
    if "context_menu_option" in value:
        import capo_quicksight.types.context_menu_option

        out["ContextMenuOption"] = (
            capo_quicksight.types.context_menu_option._serialize_json(
                value["context_menu_option"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VisualInteractionOptions:
    out: VisualInteractionOptions = {}  # type: ignore[typeddict-item]
    if data.get("VisualMenuOption") is not None:
        import capo_quicksight.types.visual_menu_option

        out["visual_menu_option"] = (
            capo_quicksight.types.visual_menu_option._deserialize_json(
                data["VisualMenuOption"]
            )
        )
    if data.get("ContextMenuOption") is not None:
        import capo_quicksight.types.context_menu_option

        out["context_menu_option"] = (
            capo_quicksight.types.context_menu_option._deserialize_json(
                data["ContextMenuOption"]
            )
        )
    return out
