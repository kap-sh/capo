"""Generated from Smithy shape ``com.amazonaws.qconnect#CreateKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.description
    import capo_qconnect.types.knowledge_base_type
    import capo_qconnect.types.name
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.rendering_configuration
    import capo_qconnect.types.server_side_encryption_configuration
    import capo_qconnect.types.source_configuration
    import capo_qconnect.types.tags
    import capo_qconnect.types.vector_ingestion_configuration


class CreateKnowledgeBaseRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="http://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    name: "capo_qconnect.types.name.Name"
    """<p>The name of the knowledge base.</p>"""
    knowledge_base_type: "capo_qconnect.types.knowledge_base_type.KnowledgeBaseType"
    """<p>The type of knowledge base. Only CUSTOM knowledge bases allow you to upload your own content. EXTERNAL knowledge bases support integrations with third-party systems whose content is synchronized automatically. </p>"""
    source_configuration: NotRequired[
        "capo_qconnect.types.source_configuration.SourceConfiguration"
    ]
    """<p>The source of the knowledge base content. Only set this argument for EXTERNAL or Managed knowledge bases.</p>"""
    rendering_configuration: NotRequired[
        "capo_qconnect.types.rendering_configuration.RenderingConfiguration"
    ]
    """<p>Information about how to render the content.</p>"""
    vector_ingestion_configuration: NotRequired[
        "capo_qconnect.types.vector_ingestion_configuration.VectorIngestionConfiguration"
    ]
    """<p>Contains details about how to ingest the documents in a data source.</p>"""
    server_side_encryption_configuration: NotRequired[
        "capo_qconnect.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration"
    ]
    """<p>The configuration information for the customer managed key used for encryption. </p> <p>This KMS key must have a policy that allows <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:Decrypt</code>, and <code>kms:GenerateDataKey*</code> permissions to the IAM identity using the key to invoke Amazon Q in Connect.</p> <p>For more information about setting up a customer managed key for Amazon Q in Connect, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/enable-q.html">Enable Amazon Q in Connect for your instance</a>.</p>"""
    description: NotRequired["capo_qconnect.types.description.Description"]
    """<p>The description.</p>"""
    tags: NotRequired["capo_qconnect.types.tags.Tags"]
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateKnowledgeBaseRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    out["knowledgeBaseType"] = value["knowledge_base_type"]
    if "source_configuration" in value:
        import capo_qconnect.types.source_configuration

        out["sourceConfiguration"] = (
            capo_qconnect.types.source_configuration._serialize_json(
                value["source_configuration"]
            )
        )
    if "rendering_configuration" in value:
        import capo_qconnect.types.rendering_configuration

        out["renderingConfiguration"] = (
            capo_qconnect.types.rendering_configuration._serialize_json(
                value["rendering_configuration"]
            )
        )
    if "vector_ingestion_configuration" in value:
        import capo_qconnect.types.vector_ingestion_configuration

        out["vectorIngestionConfiguration"] = (
            capo_qconnect.types.vector_ingestion_configuration._serialize_json(
                value["vector_ingestion_configuration"]
            )
        )
    if "server_side_encryption_configuration" in value:
        import capo_qconnect.types.server_side_encryption_configuration

        out["serverSideEncryptionConfiguration"] = (
            capo_qconnect.types.server_side_encryption_configuration._serialize_json(
                value["server_side_encryption_configuration"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_qconnect.types.tags

        out["tags"] = capo_qconnect.types.tags._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: CreateKnowledgeBaseRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source_configuration" in value:
        import capo_qconnect.types.source_configuration

        out["source_configuration"] = (
            capo_qconnect.types.source_configuration._redact_sensitive(
                value["source_configuration"]
            )
        )
    return out
