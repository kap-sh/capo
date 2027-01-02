"""Generated from Smithy shape ``com.amazonaws.translate#TextTranslationJobPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_translate.types.text_translation_job_properties

TextTranslationJobPropertiesList: TypeAlias = list[
    "capo_translate.types.text_translation_job_properties.TextTranslationJobProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TextTranslationJobPropertiesList:
    import capo_translate.types.text_translation_job_properties

    out: TextTranslationJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_translate.types.text_translation_job_properties._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TextTranslationJobPropertiesList:
    import capo_translate.types.text_translation_job_properties

    out: TextTranslationJobPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_translate.types.text_translation_job_properties._deserialize_cbor(item)
        )
    return out
