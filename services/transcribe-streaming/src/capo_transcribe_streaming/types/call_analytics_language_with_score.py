"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#CallAnalyticsLanguageWithScore``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.call_analytics_language_code
    import capo_transcribe_streaming.types.double


class CallAnalyticsLanguageWithScore(TypedDict, closed=True):
    language_code: NotRequired[
        "capo_transcribe_streaming.types.call_analytics_language_code.CallAnalyticsLanguageCode"
    ]
    """<p>The language code of the identified language.</p>"""
    score: "capo_transcribe_streaming.types.double.Double"
    """<p>The confidence score associated with the identified language code. Confidence scores are values between zero and one; larger values indicate a higher confidence in the identified language.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CallAnalyticsLanguageWithScore:
    out: CallAnalyticsLanguageWithScore = {}  # type: ignore[typeddict-item]
    if data.get("LanguageCode") is not None:
        import capo_transcribe_streaming.types.call_analytics_language_code

        out["language_code"] = (
            capo_transcribe_streaming.types.call_analytics_language_code._deserialize_json(
                data["LanguageCode"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    else:
        out["score"] = 0
    return out
