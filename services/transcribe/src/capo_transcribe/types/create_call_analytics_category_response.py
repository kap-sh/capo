"""Generated from Smithy shape ``com.amazonaws.transcribe#CreateCallAnalyticsCategoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.category_properties


class CreateCallAnalyticsCategoryResponse(TypedDict, closed=True):
    category_properties: NotRequired[
        "capo_transcribe.types.category_properties.CategoryProperties"
    ]
    """<p>Provides you with the properties of your new category, including its associated rules.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCallAnalyticsCategoryResponse:
    out: CreateCallAnalyticsCategoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("CategoryProperties") is not None:
        import capo_transcribe.types.category_properties

        out["category_properties"] = (
            capo_transcribe.types.category_properties._deserialize_aws_json_1_1(
                data["CategoryProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateCallAnalyticsCategoryResponse:
    out: CreateCallAnalyticsCategoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("CategoryProperties") is not None:
        import capo_transcribe.types.category_properties

        out["category_properties"] = (
            capo_transcribe.types.category_properties._deserialize_cbor(
                data["CategoryProperties"]
            )
        )
    return out
