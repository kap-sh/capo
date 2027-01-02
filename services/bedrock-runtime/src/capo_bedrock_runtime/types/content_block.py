"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ContentBlock``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.audio_block
    import capo_bedrock_runtime.types.cache_point_block
    import capo_bedrock_runtime.types.citations_content_block
    import capo_bedrock_runtime.types.document_block
    import capo_bedrock_runtime.types.guardrail_converse_content_block
    import capo_bedrock_runtime.types.image_block
    import capo_bedrock_runtime.types.reasoning_content_block
    import capo_bedrock_runtime.types.search_result_block
    import capo_bedrock_runtime.types.tool_addition_block
    import capo_bedrock_runtime.types.tool_removal_block
    import capo_bedrock_runtime.types.tool_result_block
    import capo_bedrock_runtime.types.tool_use_block
    import capo_bedrock_runtime.types.video_block


class ContentBlockTextMember(TypedDict, closed=True):
    text: "str"


class ContentBlockImageMember(TypedDict, closed=True):
    image: "capo_bedrock_runtime.types.image_block.ImageBlock"


class ContentBlockDocumentMember(TypedDict, closed=True):
    document: "capo_bedrock_runtime.types.document_block.DocumentBlock"


class ContentBlockVideoMember(TypedDict, closed=True):
    video: "capo_bedrock_runtime.types.video_block.VideoBlock"


class ContentBlockAudioMember(TypedDict, closed=True):
    audio: "capo_bedrock_runtime.types.audio_block.AudioBlock"


class ContentBlockToolUseMember(TypedDict, closed=True):
    toolUse: "capo_bedrock_runtime.types.tool_use_block.ToolUseBlock"


class ContentBlockToolResultMember(TypedDict, closed=True):
    toolResult: "capo_bedrock_runtime.types.tool_result_block.ToolResultBlock"


class ContentBlockGuardContentMember(TypedDict, closed=True):
    guardContent: "capo_bedrock_runtime.types.guardrail_converse_content_block.GuardrailConverseContentBlock"


class ContentBlockCachePointMember(TypedDict, closed=True):
    cachePoint: "capo_bedrock_runtime.types.cache_point_block.CachePointBlock"


class ContentBlockReasoningContentMember(TypedDict, closed=True):
    reasoningContent: (
        "capo_bedrock_runtime.types.reasoning_content_block.ReasoningContentBlock"
    )


class ContentBlockCitationsContentMember(TypedDict, closed=True):
    citationsContent: (
        "capo_bedrock_runtime.types.citations_content_block.CitationsContentBlock"
    )


class ContentBlockSearchResultMember(TypedDict, closed=True):
    searchResult: "capo_bedrock_runtime.types.search_result_block.SearchResultBlock"


class ContentBlockToolAdditionMember(TypedDict, closed=True):
    toolAddition: "capo_bedrock_runtime.types.tool_addition_block.ToolAdditionBlock"


class ContentBlockToolRemovalMember(TypedDict, closed=True):
    toolRemoval: "capo_bedrock_runtime.types.tool_removal_block.ToolRemovalBlock"


ContentBlock: TypeAlias = (
    ContentBlockTextMember
    | ContentBlockImageMember
    | ContentBlockDocumentMember
    | ContentBlockVideoMember
    | ContentBlockAudioMember
    | ContentBlockToolUseMember
    | ContentBlockToolResultMember
    | ContentBlockGuardContentMember
    | ContentBlockCachePointMember
    | ContentBlockReasoningContentMember
    | ContentBlockCitationsContentMember
    | ContentBlockSearchResultMember
    | ContentBlockToolAdditionMember
    | ContentBlockToolRemovalMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    elif "image" in value:
        import capo_bedrock_runtime.types.image_block

        return {
            "image": capo_bedrock_runtime.types.image_block._serialize_json(
                value["image"]
            )
        }
    elif "document" in value:
        import capo_bedrock_runtime.types.document_block

        return {
            "document": capo_bedrock_runtime.types.document_block._serialize_json(
                value["document"]
            )
        }
    elif "video" in value:
        import capo_bedrock_runtime.types.video_block

        return {
            "video": capo_bedrock_runtime.types.video_block._serialize_json(
                value["video"]
            )
        }
    elif "audio" in value:
        import capo_bedrock_runtime.types.audio_block

        return {
            "audio": capo_bedrock_runtime.types.audio_block._serialize_json(
                value["audio"]
            )
        }
    elif "toolUse" in value:
        import capo_bedrock_runtime.types.tool_use_block

        return {
            "toolUse": capo_bedrock_runtime.types.tool_use_block._serialize_json(
                value["toolUse"]
            )
        }
    elif "toolResult" in value:
        import capo_bedrock_runtime.types.tool_result_block

        return {
            "toolResult": capo_bedrock_runtime.types.tool_result_block._serialize_json(
                value["toolResult"]
            )
        }
    elif "guardContent" in value:
        import capo_bedrock_runtime.types.guardrail_converse_content_block

        return {
            "guardContent": capo_bedrock_runtime.types.guardrail_converse_content_block._serialize_json(
                value["guardContent"]
            )
        }
    elif "cachePoint" in value:
        import capo_bedrock_runtime.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_runtime.types.cache_point_block._serialize_json(
                value["cachePoint"]
            )
        }
    elif "reasoningContent" in value:
        import capo_bedrock_runtime.types.reasoning_content_block

        return {
            "reasoningContent": capo_bedrock_runtime.types.reasoning_content_block._serialize_json(
                value["reasoningContent"]
            )
        }
    elif "citationsContent" in value:
        import capo_bedrock_runtime.types.citations_content_block

        return {
            "citationsContent": capo_bedrock_runtime.types.citations_content_block._serialize_json(
                value["citationsContent"]
            )
        }
    elif "searchResult" in value:
        import capo_bedrock_runtime.types.search_result_block

        return {
            "searchResult": capo_bedrock_runtime.types.search_result_block._serialize_json(
                value["searchResult"]
            )
        }
    elif "toolAddition" in value:
        import capo_bedrock_runtime.types.tool_addition_block

        return {
            "toolAddition": capo_bedrock_runtime.types.tool_addition_block._serialize_json(
                value["toolAddition"]
            )
        }
    elif "toolRemoval" in value:
        import capo_bedrock_runtime.types.tool_removal_block

        return {
            "toolRemoval": capo_bedrock_runtime.types.tool_removal_block._serialize_json(
                value["toolRemoval"]
            )
        }
    else:
        raise SerializationError("ContentBlock: no variant present")


def _deserialize_json(data: dict) -> ContentBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
    elif data.get("image") is not None:
        import capo_bedrock_runtime.types.image_block

        return {
            "image": capo_bedrock_runtime.types.image_block._deserialize_json(
                data["image"]
            )
        }
    elif data.get("document") is not None:
        import capo_bedrock_runtime.types.document_block

        return {
            "document": capo_bedrock_runtime.types.document_block._deserialize_json(
                data["document"]
            )
        }
    elif data.get("video") is not None:
        import capo_bedrock_runtime.types.video_block

        return {
            "video": capo_bedrock_runtime.types.video_block._deserialize_json(
                data["video"]
            )
        }
    elif data.get("audio") is not None:
        import capo_bedrock_runtime.types.audio_block

        return {
            "audio": capo_bedrock_runtime.types.audio_block._deserialize_json(
                data["audio"]
            )
        }
    elif data.get("toolUse") is not None:
        import capo_bedrock_runtime.types.tool_use_block

        return {
            "toolUse": capo_bedrock_runtime.types.tool_use_block._deserialize_json(
                data["toolUse"]
            )
        }
    elif data.get("toolResult") is not None:
        import capo_bedrock_runtime.types.tool_result_block

        return {
            "toolResult": capo_bedrock_runtime.types.tool_result_block._deserialize_json(
                data["toolResult"]
            )
        }
    elif data.get("guardContent") is not None:
        import capo_bedrock_runtime.types.guardrail_converse_content_block

        return {
            "guardContent": capo_bedrock_runtime.types.guardrail_converse_content_block._deserialize_json(
                data["guardContent"]
            )
        }
    elif data.get("cachePoint") is not None:
        import capo_bedrock_runtime.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_runtime.types.cache_point_block._deserialize_json(
                data["cachePoint"]
            )
        }
    elif data.get("reasoningContent") is not None:
        import capo_bedrock_runtime.types.reasoning_content_block

        return {
            "reasoningContent": capo_bedrock_runtime.types.reasoning_content_block._deserialize_json(
                data["reasoningContent"]
            )
        }
    elif data.get("citationsContent") is not None:
        import capo_bedrock_runtime.types.citations_content_block

        return {
            "citationsContent": capo_bedrock_runtime.types.citations_content_block._deserialize_json(
                data["citationsContent"]
            )
        }
    elif data.get("searchResult") is not None:
        import capo_bedrock_runtime.types.search_result_block

        return {
            "searchResult": capo_bedrock_runtime.types.search_result_block._deserialize_json(
                data["searchResult"]
            )
        }
    elif data.get("toolAddition") is not None:
        import capo_bedrock_runtime.types.tool_addition_block

        return {
            "toolAddition": capo_bedrock_runtime.types.tool_addition_block._deserialize_json(
                data["toolAddition"]
            )
        }
    elif data.get("toolRemoval") is not None:
        import capo_bedrock_runtime.types.tool_removal_block

        return {
            "toolRemoval": capo_bedrock_runtime.types.tool_removal_block._deserialize_json(
                data["toolRemoval"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ContentBlock: no recognized variant key")


def _redact_sensitive(value: ContentBlock) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "image" in value:
        import capo_bedrock_runtime.types.image_block

        out["image"] = capo_bedrock_runtime.types.image_block._redact_sensitive(
            value["image"]
        )
    if "audio" in value:
        import capo_bedrock_runtime.types.audio_block

        out["audio"] = capo_bedrock_runtime.types.audio_block._redact_sensitive(
            value["audio"]
        )
    if "toolResult" in value:
        import capo_bedrock_runtime.types.tool_result_block

        out["toolResult"] = (
            capo_bedrock_runtime.types.tool_result_block._redact_sensitive(
                value["toolResult"]
            )
        )
    if "guardContent" in value:
        import capo_bedrock_runtime.types.guardrail_converse_content_block

        out["guardContent"] = (
            capo_bedrock_runtime.types.guardrail_converse_content_block._redact_sensitive(
                value["guardContent"]
            )
        )
    if "reasoningContent" in value:
        out["reasoningContent"] = "*** Sensitive Data Redacted ***"
    return out
