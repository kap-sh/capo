"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#MetadataConfigurationForReranking``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.reranking_metadata_selection_mode
    import capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration


class MetadataConfigurationForReranking(TypedDict, closed=True):
    selection_mode: "capo_bedrock_agent_runtime.types.reranking_metadata_selection_mode.RerankingMetadataSelectionMode"
    """<p>Specifies whether to consider all metadata when reranking, or only the metadata that you select. If you specify <code>SELECTIVE</code>, include the <code>selectiveModeConfiguration</code> field.</p>"""
    selective_mode_configuration: NotRequired[
        "capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration.RerankingMetadataSelectiveModeConfiguration"
    ]
    """<p>Contains configurations for the metadata fields to include or exclude when considering reranking.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataConfigurationForReranking) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.reranking_metadata_selection_mode

    out["selectionMode"] = (
        capo_bedrock_agent_runtime.types.reranking_metadata_selection_mode._serialize_json(
            value["selection_mode"]
        )
    )
    if "selective_mode_configuration" in value:
        import capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration

        out["selectiveModeConfiguration"] = (
            capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration._serialize_json(
                value["selective_mode_configuration"]
            )
        )
    return out


def _redact_sensitive(value: MetadataConfigurationForReranking) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "selective_mode_configuration" in value:
        import capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration

        out["selective_mode_configuration"] = (
            capo_bedrock_agent_runtime.types.reranking_metadata_selective_mode_configuration._redact_sensitive(
                value["selective_mode_configuration"]
            )
        )
    return out
