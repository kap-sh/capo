"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardCustomizationVisualOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.visual_customization_fields_configuration


class DashboardCustomizationVisualOptions(TypedDict, closed=True):
    fields_configuration: NotRequired[
        "capo_quicksight.types.visual_customization_fields_configuration.VisualCustomizationFieldsConfiguration"
    ]
    """<p>The configuration that controls field customization options available to dashboard readers for a visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DashboardCustomizationVisualOptions) -> dict:
    out: dict = {}
    if "fields_configuration" in value:
        import capo_quicksight.types.visual_customization_fields_configuration

        out["FieldsConfiguration"] = (
            capo_quicksight.types.visual_customization_fields_configuration._serialize_json(
                value["fields_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DashboardCustomizationVisualOptions:
    out: DashboardCustomizationVisualOptions = {}  # type: ignore[typeddict-item]
    if data.get("FieldsConfiguration") is not None:
        import capo_quicksight.types.visual_customization_fields_configuration

        out["fields_configuration"] = (
            capo_quicksight.types.visual_customization_fields_configuration._deserialize_json(
                data["FieldsConfiguration"]
            )
        )
    return out
