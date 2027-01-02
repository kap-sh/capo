"""Generated from Smithy shape ``com.amazonaws.quicksight#LabelOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_configuration
    import capo_quicksight.types.string
    import capo_quicksight.types.visibility


class LabelOptions(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>Determines whether or not the label is visible.</p>"""
    font_configuration: NotRequired[
        "capo_quicksight.types.font_configuration.FontConfiguration"
    ]
    """<p>The font configuration of the label.</p>"""
    custom_label: NotRequired["capo_quicksight.types.string.String"]
    """<p>The text for the label.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LabelOptions) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "font_configuration" in value:
        import capo_quicksight.types.font_configuration

        out["FontConfiguration"] = (
            capo_quicksight.types.font_configuration._serialize_json(
                value["font_configuration"]
            )
        )
    if "custom_label" in value:
        out["CustomLabel"] = value["custom_label"]
    return out


def _deserialize_json(data: dict) -> LabelOptions:
    out: LabelOptions = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("FontConfiguration") is not None:
        import capo_quicksight.types.font_configuration

        out["font_configuration"] = (
            capo_quicksight.types.font_configuration._deserialize_json(
                data["FontConfiguration"]
            )
        )
    if data.get("CustomLabel") is not None:
        out["custom_label"] = data["CustomLabel"]
    return out
