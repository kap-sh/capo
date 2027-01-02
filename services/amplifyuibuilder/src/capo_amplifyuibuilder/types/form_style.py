"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form_style_config


class FormStyle(TypedDict, closed=True):
    horizontal_gap: NotRequired[
        "capo_amplifyuibuilder.types.form_style_config.FormStyleConfig"
    ]
    """<p>The spacing for the horizontal gap.</p>"""
    vertical_gap: NotRequired[
        "capo_amplifyuibuilder.types.form_style_config.FormStyleConfig"
    ]
    """<p>The spacing for the vertical gap.</p>"""
    outer_padding: NotRequired[
        "capo_amplifyuibuilder.types.form_style_config.FormStyleConfig"
    ]
    """<p>The size of the outer padding for the form.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FormStyle) -> dict:
    out: dict = {}
    if "horizontal_gap" in value:
        import capo_amplifyuibuilder.types.form_style_config

        out["horizontalGap"] = (
            capo_amplifyuibuilder.types.form_style_config._serialize_json(
                value["horizontal_gap"]
            )
        )
    if "vertical_gap" in value:
        import capo_amplifyuibuilder.types.form_style_config

        out["verticalGap"] = (
            capo_amplifyuibuilder.types.form_style_config._serialize_json(
                value["vertical_gap"]
            )
        )
    if "outer_padding" in value:
        import capo_amplifyuibuilder.types.form_style_config

        out["outerPadding"] = (
            capo_amplifyuibuilder.types.form_style_config._serialize_json(
                value["outer_padding"]
            )
        )
    return out


def _deserialize_json(data: dict) -> FormStyle:
    out: FormStyle = {}  # type: ignore[typeddict-item]
    if data.get("horizontalGap") is not None:
        import capo_amplifyuibuilder.types.form_style_config

        out["horizontal_gap"] = (
            capo_amplifyuibuilder.types.form_style_config._deserialize_json(
                data["horizontalGap"]
            )
        )
    if data.get("verticalGap") is not None:
        import capo_amplifyuibuilder.types.form_style_config

        out["vertical_gap"] = (
            capo_amplifyuibuilder.types.form_style_config._deserialize_json(
                data["verticalGap"]
            )
        )
    if data.get("outerPadding") is not None:
        import capo_amplifyuibuilder.types.form_style_config

        out["outer_padding"] = (
            capo_amplifyuibuilder.types.form_style_config._deserialize_json(
                data["outerPadding"]
            )
        )
    return out
