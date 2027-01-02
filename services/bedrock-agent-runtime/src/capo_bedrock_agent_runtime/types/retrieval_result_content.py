"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.audio_segment
    import capo_bedrock_agent_runtime.types.retrieval_result_content_row
    import capo_bedrock_agent_runtime.types.retrieval_result_content_type
    import capo_bedrock_agent_runtime.types.video_segment


class RetrievalResultContent(TypedDict, closed=True):
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_result_content_type.RetrievalResultContentType"
    ]
    """<p>The type of content in the retrieval result.</p>"""
    text: "str"
    """<p>The cited text from the data source.</p>"""
    byte_content: NotRequired["str"]
    """<p>A data URI with base64-encoded content from the data source. The URI is in the following format: returned in the following format: <code>data:image/jpeg;base64,${base64-encoded string}</code>.</p>"""
    video: NotRequired["capo_bedrock_agent_runtime.types.video_segment.VideoSegment"]
    """<p>Video segment information when the retrieval result contains video content.</p>"""
    audio: NotRequired["capo_bedrock_agent_runtime.types.audio_segment.AudioSegment"]
    """<p>Audio segment information when the retrieval result contains audio content.</p>"""
    row: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_result_content_row.RetrievalResultContentRow"
    ]
    """<p>Specifies information about the rows with the cells to return in retrieval.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultContent:
    out: RetrievalResultContent = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_content_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_content_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("text") is not None:
        out["text"] = data["text"]
    else:
        out["text"] = ""
    if data.get("byteContent") is not None:
        out["byte_content"] = data["byteContent"]
    if data.get("video") is not None:
        import capo_bedrock_agent_runtime.types.video_segment

        out["video"] = capo_bedrock_agent_runtime.types.video_segment._deserialize_json(
            data["video"]
        )
    if data.get("audio") is not None:
        import capo_bedrock_agent_runtime.types.audio_segment

        out["audio"] = capo_bedrock_agent_runtime.types.audio_segment._deserialize_json(
            data["audio"]
        )
    if data.get("row") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_content_row

        out["row"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_content_row._deserialize_json(
                data["row"]
            )
        )
    return out
