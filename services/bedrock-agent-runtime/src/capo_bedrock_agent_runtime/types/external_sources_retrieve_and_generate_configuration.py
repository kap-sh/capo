"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ExternalSourcesRetrieveAndGenerateConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.bedrock_model_arn
    import capo_bedrock_agent_runtime.types.external_sources
    import capo_bedrock_agent_runtime.types.external_sources_generation_configuration


class ExternalSourcesRetrieveAndGenerateConfiguration(TypedDict, closed=True):
    model_arn: "capo_bedrock_agent_runtime.types.bedrock_model_arn.BedrockModelArn"
    """<p>The model Amazon Resource Name (ARN) for the external source wrapper object in the <code>retrieveAndGenerate</code> function.</p>"""
    sources: "capo_bedrock_agent_runtime.types.external_sources.ExternalSources"
    """<p>The document for the external source wrapper object in the <code>retrieveAndGenerate</code> function.</p>"""
    generation_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.external_sources_generation_configuration.ExternalSourcesGenerationConfiguration"
    ]
    """<p>The prompt used with the external source wrapper object with the <code>retrieveAndGenerate</code> function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExternalSourcesRetrieveAndGenerateConfiguration) -> dict:
    out: dict = {}
    out["modelArn"] = value["model_arn"]
    import capo_bedrock_agent_runtime.types.external_sources

    out["sources"] = capo_bedrock_agent_runtime.types.external_sources._serialize_json(
        value["sources"]
    )
    if "generation_configuration" in value:
        import capo_bedrock_agent_runtime.types.external_sources_generation_configuration

        out["generationConfiguration"] = (
            capo_bedrock_agent_runtime.types.external_sources_generation_configuration._serialize_json(
                value["generation_configuration"]
            )
        )
    return out


def _redact_sensitive(
    value: ExternalSourcesRetrieveAndGenerateConfiguration,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sources" in value:
        import capo_bedrock_agent_runtime.types.external_sources

        out["sources"] = (
            capo_bedrock_agent_runtime.types.external_sources._redact_sensitive(
                value["sources"]
            )
        )
    if "generation_configuration" in value:
        import capo_bedrock_agent_runtime.types.external_sources_generation_configuration

        out["generation_configuration"] = (
            capo_bedrock_agent_runtime.types.external_sources_generation_configuration._redact_sensitive(
                value["generation_configuration"]
            )
        )
    return out
