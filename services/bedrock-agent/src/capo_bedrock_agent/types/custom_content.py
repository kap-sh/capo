"""Generated from Smithy shape ``com.amazonaws.bedrockagent#CustomContent``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.custom_document_identifier
    import capo_bedrock_agent.types.custom_s3_location
    import capo_bedrock_agent.types.custom_source_type
    import capo_bedrock_agent.types.inline_content


class CustomContent(TypedDict, closed=True):
    custom_document_identifier: (
        "capo_bedrock_agent.types.custom_document_identifier.CustomDocumentIdentifier"
    )
    """<p>A unique identifier for the document.</p>"""
    source_type: "capo_bedrock_agent.types.custom_source_type.CustomSourceType"
    """<p>The source of the data to ingest.</p>"""
    s3_location: NotRequired[
        "capo_bedrock_agent.types.custom_s3_location.CustomS3Location"
    ]
    """<p>Contains information about the Amazon S3 location of the file from which to ingest data.</p>"""
    inline_content: NotRequired["capo_bedrock_agent.types.inline_content.InlineContent"]
    """<p>Contains information about content defined inline to ingest into a knowledge base.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomContent) -> dict:
    out: dict = {}
    import capo_bedrock_agent.types.custom_document_identifier

    out["customDocumentIdentifier"] = (
        capo_bedrock_agent.types.custom_document_identifier._serialize_json(
            value["custom_document_identifier"]
        )
    )
    import capo_bedrock_agent.types.custom_source_type

    out["sourceType"] = capo_bedrock_agent.types.custom_source_type._serialize_json(
        value["source_type"]
    )
    if "s3_location" in value:
        import capo_bedrock_agent.types.custom_s3_location

        out["s3Location"] = capo_bedrock_agent.types.custom_s3_location._serialize_json(
            value["s3_location"]
        )
    if "inline_content" in value:
        import capo_bedrock_agent.types.inline_content

        out["inlineContent"] = capo_bedrock_agent.types.inline_content._serialize_json(
            value["inline_content"]
        )
    return out


def _redact_sensitive(value: CustomContent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inline_content" in value:
        import capo_bedrock_agent.types.inline_content

        out["inline_content"] = (
            capo_bedrock_agent.types.inline_content._redact_sensitive(
                value["inline_content"]
            )
        )
    return out
