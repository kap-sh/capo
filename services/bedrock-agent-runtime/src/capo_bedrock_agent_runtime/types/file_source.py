"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FileSource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.byte_content_file
    import capo_bedrock_agent_runtime.types.file_source_type
    import capo_bedrock_agent_runtime.types.s3_object_file


class FileSource(TypedDict, closed=True):
    source_type: "capo_bedrock_agent_runtime.types.file_source_type.FileSourceType"
    """<p>The source type of the files to attach.</p>"""
    s3_location: NotRequired[
        "capo_bedrock_agent_runtime.types.s3_object_file.S3ObjectFile"
    ]
    """<p>The s3 location of the files to attach.</p>"""
    byte_content: NotRequired[
        "capo_bedrock_agent_runtime.types.byte_content_file.ByteContentFile"
    ]
    """<p>The data and the text of the attached files.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FileSource) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.file_source_type

    out["sourceType"] = (
        capo_bedrock_agent_runtime.types.file_source_type._serialize_json(
            value["source_type"]
        )
    )
    if "s3_location" in value:
        import capo_bedrock_agent_runtime.types.s3_object_file

        out["s3Location"] = (
            capo_bedrock_agent_runtime.types.s3_object_file._serialize_json(
                value["s3_location"]
            )
        )
    if "byte_content" in value:
        import capo_bedrock_agent_runtime.types.byte_content_file

        out["byteContent"] = (
            capo_bedrock_agent_runtime.types.byte_content_file._serialize_json(
                value["byte_content"]
            )
        )
    return out


def _redact_sensitive(value: FileSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "byte_content" in value:
        import capo_bedrock_agent_runtime.types.byte_content_file

        out["byte_content"] = (
            capo_bedrock_agent_runtime.types.byte_content_file._redact_sensitive(
                value["byte_content"]
            )
        )
    return out
