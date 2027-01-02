"""Generated from Smithy shape ``com.amazonaws.translate#DescribeTextTranslationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_translate.types.text_translation_job_properties


class DescribeTextTranslationJobResponse(TypedDict, closed=True):
    text_translation_job_properties: NotRequired[
        "capo_translate.types.text_translation_job_properties.TextTranslationJobProperties"
    ]
    """<p>An object that contains the properties associated with an asynchronous batch translation job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTextTranslationJobResponse:
    out: DescribeTextTranslationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("TextTranslationJobProperties") is not None:
        import capo_translate.types.text_translation_job_properties

        out["text_translation_job_properties"] = (
            capo_translate.types.text_translation_job_properties._deserialize_aws_json_1_1(
                data["TextTranslationJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeTextTranslationJobResponse:
    out: DescribeTextTranslationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("TextTranslationJobProperties") is not None:
        import capo_translate.types.text_translation_job_properties

        out["text_translation_job_properties"] = (
            capo_translate.types.text_translation_job_properties._deserialize_cbor(
                data["TextTranslationJobProperties"]
            )
        )
    return out
