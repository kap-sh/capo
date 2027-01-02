"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#Result``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.alternative_list
    import capo_transcribe_streaming.types.boolean
    import capo_transcribe_streaming.types.double
    import capo_transcribe_streaming.types.language_code
    import capo_transcribe_streaming.types.language_identification
    import capo_transcribe_streaming.types.string


class Result(TypedDict, closed=True):
    result_id: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>Provides a unique identifier for the <code>Result</code>.</p>"""
    start_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The start time of the <code>Result</code> in seconds, with millisecond precision (e.g., 1.056).</p>"""
    end_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The end time of the <code>Result</code> in seconds, with millisecond precision (e.g., 1.056).</p>"""
    is_partial: "capo_transcribe_streaming.types.boolean.Boolean"
    """<p>Indicates if the segment is complete.</p> <p>If <code>IsPartial</code> is <code>true</code>, the segment is not complete. If <code>IsPartial</code> is <code>false</code>, the segment is complete.</p>"""
    alternatives: NotRequired[
        "capo_transcribe_streaming.types.alternative_list.AlternativeList"
    ]
    """<p>A list of possible alternative transcriptions for the input audio. Each alternative may contain one or more of <code>Items</code>, <code>Entities</code>, or <code>Transcript</code>.</p>"""
    channel_id: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>Indicates which audio channel is associated with the <code>Result</code>.</p>"""
    language_code: NotRequired[
        "capo_transcribe_streaming.types.language_code.LanguageCode"
    ]
    """<p>The language code that represents the language spoken in your audio stream.</p>"""
    language_identification: NotRequired[
        "capo_transcribe_streaming.types.language_identification.LanguageIdentification"
    ]
    """<p>The language code of the dominant language identified in your stream.</p> <p>If you enabled channel identification and each channel of your audio contains a different language, you may have more than one result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Result:
    out: Result = {}  # type: ignore[typeddict-item]
    if data.get("ResultId") is not None:
        out["result_id"] = data["ResultId"]
    if data.get("StartTime") is not None:
        out["start_time"] = float(data["StartTime"])
    else:
        out["start_time"] = 0
    if data.get("EndTime") is not None:
        out["end_time"] = float(data["EndTime"])
    else:
        out["end_time"] = 0
    if data.get("IsPartial") is not None:
        out["is_partial"] = data["IsPartial"]
    else:
        out["is_partial"] = False
    if data.get("Alternatives") is not None:
        import capo_transcribe_streaming.types.alternative_list

        out["alternatives"] = (
            capo_transcribe_streaming.types.alternative_list._deserialize_json(
                data["Alternatives"]
            )
        )
    if data.get("ChannelId") is not None:
        out["channel_id"] = data["ChannelId"]
    if data.get("LanguageCode") is not None:
        import capo_transcribe_streaming.types.language_code

        out["language_code"] = (
            capo_transcribe_streaming.types.language_code._deserialize_json(
                data["LanguageCode"]
            )
        )
    if data.get("LanguageIdentification") is not None:
        import capo_transcribe_streaming.types.language_identification

        out["language_identification"] = (
            capo_transcribe_streaming.types.language_identification._deserialize_json(
                data["LanguageIdentification"]
            )
        )
    return out
