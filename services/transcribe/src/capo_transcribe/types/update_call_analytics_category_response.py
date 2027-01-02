"""Generated from Smithy shape ``com.amazonaws.transcribe#UpdateCallAnalyticsCategoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.category_properties


class UpdateCallAnalyticsCategoryResponse(TypedDict, closed=True):
    category_properties: NotRequired[
        "capo_transcribe.types.category_properties.CategoryProperties"
    ]
    """<p>Provides you with the properties of the Call Analytics category you specified in your <code>UpdateCallAnalyticsCategory</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateCallAnalyticsCategoryResponse:
    out: UpdateCallAnalyticsCategoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("CategoryProperties") is not None:
        import capo_transcribe.types.category_properties

        out["category_properties"] = (
            capo_transcribe.types.category_properties._deserialize_aws_json_1_1(
                data["CategoryProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateCallAnalyticsCategoryResponse:
    out: UpdateCallAnalyticsCategoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("CategoryProperties") is not None:
        import capo_transcribe.types.category_properties

        out["category_properties"] = (
            capo_transcribe.types.category_properties._deserialize_cbor(
                data["CategoryProperties"]
            )
        )
    return out
