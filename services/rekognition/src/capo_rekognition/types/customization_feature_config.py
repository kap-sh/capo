"""Generated from Smithy shape ``com.amazonaws.rekognition#CustomizationFeatureConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.customization_feature_content_moderation_config


class CustomizationFeatureConfig(TypedDict, closed=True):
    content_moderation: NotRequired[
        "capo_rekognition.types.customization_feature_content_moderation_config.CustomizationFeatureContentModerationConfig"
    ]
    """<p>Configuration options for Custom Moderation training.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomizationFeatureConfig) -> dict:
    out: dict = {}
    if "content_moderation" in value:
        import capo_rekognition.types.customization_feature_content_moderation_config

        out["ContentModeration"] = (
            capo_rekognition.types.customization_feature_content_moderation_config._serialize_aws_json_1_1(
                value["content_moderation"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CustomizationFeatureConfig:
    out: CustomizationFeatureConfig = {}  # type: ignore[typeddict-item]
    if data.get("ContentModeration") is not None:
        import capo_rekognition.types.customization_feature_content_moderation_config

        out["content_moderation"] = (
            capo_rekognition.types.customization_feature_content_moderation_config._deserialize_aws_json_1_1(
                data["ContentModeration"]
            )
        )
    return out
