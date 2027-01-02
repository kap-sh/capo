"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ByteContentDoc``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.byte_content_blob
    import capo_bedrock_agent_runtime.types.content_type
    import capo_bedrock_agent_runtime.types.identifier


class ByteContentDoc(TypedDict, closed=True):
    identifier: "capo_bedrock_agent_runtime.types.identifier.Identifier"
    """<p>The file name of the document contained in the wrapper object.</p>"""
    content_type: "capo_bedrock_agent_runtime.types.content_type.ContentType"
    """<p>The MIME type of the document contained in the wrapper object.</p>"""
    data: "capo_bedrock_agent_runtime.types.byte_content_blob.ByteContentBlob"
    """<p>The byte value of the file to upload, encoded as a Base-64 string.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ByteContentDoc) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    out["contentType"] = value["content_type"]
    import capo_bedrock_agent_runtime.types.byte_content_blob

    out["data"] = capo_bedrock_agent_runtime.types.byte_content_blob._serialize_json(
        value["data"]
    )
    return out


def _redact_sensitive(value: ByteContentDoc) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "identifier" in value:
        out["identifier"] = "*** Sensitive Data Redacted ***"
    if "data" in value:
        out["data"] = "*** Sensitive Data Redacted ***"
    return out
