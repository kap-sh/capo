"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomContentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.custom_content_image_scaling_configuration
    import capo_quicksight.types.custom_content_type
    import capo_quicksight.types.url_operation_template
    import capo_quicksight.types.visual_interaction_options


class CustomContentConfiguration(TypedDict, closed=True):
    content_url: NotRequired[
        "capo_quicksight.types.url_operation_template.URLOperationTemplate"
    ]
    """<p>The input URL that links to the custom content that you want in the custom visual.</p>"""
    content_type: NotRequired[
        "capo_quicksight.types.custom_content_type.CustomContentType"
    ]
    """<p>The content type of the custom content visual. You can use this to have the visual render as an image.</p>"""
    image_scaling: NotRequired[
        "capo_quicksight.types.custom_content_image_scaling_configuration.CustomContentImageScalingConfiguration"
    ]
    """<p>The sizing options for the size of the custom content visual. This structure is required when the <code>ContentType</code> of the visual is <code>'IMAGE'</code>.</p>"""
    interactions: NotRequired[
        "capo_quicksight.types.visual_interaction_options.VisualInteractionOptions"
    ]
    """<p>The general visual interactions setup for a visual.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomContentConfiguration) -> dict:
    out: dict = {}
    if "content_url" in value:
        out["ContentUrl"] = value["content_url"]
    if "content_type" in value:
        import capo_quicksight.types.custom_content_type

        out["ContentType"] = capo_quicksight.types.custom_content_type._serialize_json(
            value["content_type"]
        )
    if "image_scaling" in value:
        import capo_quicksight.types.custom_content_image_scaling_configuration

        out["ImageScaling"] = (
            capo_quicksight.types.custom_content_image_scaling_configuration._serialize_json(
                value["image_scaling"]
            )
        )
    if "interactions" in value:
        import capo_quicksight.types.visual_interaction_options

        out["Interactions"] = (
            capo_quicksight.types.visual_interaction_options._serialize_json(
                value["interactions"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CustomContentConfiguration:
    out: CustomContentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ContentUrl") is not None:
        out["content_url"] = data["ContentUrl"]
    if data.get("ContentType") is not None:
        import capo_quicksight.types.custom_content_type

        out["content_type"] = (
            capo_quicksight.types.custom_content_type._deserialize_json(
                data["ContentType"]
            )
        )
    if data.get("ImageScaling") is not None:
        import capo_quicksight.types.custom_content_image_scaling_configuration

        out["image_scaling"] = (
            capo_quicksight.types.custom_content_image_scaling_configuration._deserialize_json(
                data["ImageScaling"]
            )
        )
    if data.get("Interactions") is not None:
        import capo_quicksight.types.visual_interaction_options

        out["interactions"] = (
            capo_quicksight.types.visual_interaction_options._deserialize_json(
                data["Interactions"]
            )
        )
    return out
