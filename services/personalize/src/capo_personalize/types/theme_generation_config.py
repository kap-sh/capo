"""Generated from Smithy shape ``com.amazonaws.personalize#ThemeGenerationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_personalize.errors import DeserializationError

if TYPE_CHECKING:
    import capo_personalize.types.fields_for_theme_generation


class ThemeGenerationConfig(TypedDict, closed=True):
    fields_for_theme_generation: (
        "capo_personalize.types.fields_for_theme_generation.FieldsForThemeGeneration"
    )
    """<p>Fields used to generate descriptive themes for a batch inference job.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ThemeGenerationConfig) -> dict:
    out: dict = {}
    import capo_personalize.types.fields_for_theme_generation

    out["fieldsForThemeGeneration"] = (
        capo_personalize.types.fields_for_theme_generation._serialize_aws_json_1_1(
            value["fields_for_theme_generation"]
        )
    )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ThemeGenerationConfig:
    out: ThemeGenerationConfig = {}  # type: ignore[typeddict-item]
    if data.get("fieldsForThemeGeneration") is not None:
        import capo_personalize.types.fields_for_theme_generation

        out["fields_for_theme_generation"] = (
            capo_personalize.types.fields_for_theme_generation._deserialize_aws_json_1_1(
                data["fieldsForThemeGeneration"]
            )
        )
    else:
        raise DeserializationError(
            "ThemeGenerationConfig.fields_for_theme_generation required"
        )
    return out
