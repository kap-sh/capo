"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#TraceGenerationSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.generation_sampling_config
    import capo_bedrock_agentcore.types.generation_selection
    import capo_bedrock_agentcore.types.ground_truth_config
    import capo_bedrock_agentcore.types.redaction_configuration
    import capo_bedrock_agentcore.types.trace_source_config


class TraceGenerationSource(TypedDict, closed=True):
    source_config: "capo_bedrock_agentcore.types.trace_source_config.TraceSourceConfig"
    """<p>Where to read the sessions from.</p>"""
    selection: NotRequired[
        "capo_bedrock_agentcore.types.generation_selection.GenerationSelection"
    ]
    """<p>How to choose sessions from the source. If you don't specify a selection, the generation uses every session in the source and time window that has at most 100 turns.</p>"""
    sampling: NotRequired[
        "capo_bedrock_agentcore.types.generation_sampling_config.GenerationSamplingConfig"
    ]
    """<p>How many scenarios to generate from the selected sessions.</p>"""
    ground_truth: NotRequired[
        "capo_bedrock_agentcore.types.ground_truth_config.GroundTruthConfig"
    ]
    """<p>Reference fields to copy from the sessions into the examples. If you don't specify this, the examples have no reference fields.</p>"""
    redaction_configuration: NotRequired[
        "capo_bedrock_agentcore.types.redaction_configuration.RedactionConfiguration"
    ]
    """<p>Sensitive data to mask in the examples. If you don't specify this, nothing is redacted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TraceGenerationSource) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.trace_source_config

    out["sourceConfig"] = (
        capo_bedrock_agentcore.types.trace_source_config._serialize_json(
            value["source_config"]
        )
    )
    if "selection" in value:
        import capo_bedrock_agentcore.types.generation_selection

        out["selection"] = (
            capo_bedrock_agentcore.types.generation_selection._serialize_json(
                value["selection"]
            )
        )
    if "sampling" in value:
        import capo_bedrock_agentcore.types.generation_sampling_config

        out["sampling"] = (
            capo_bedrock_agentcore.types.generation_sampling_config._serialize_json(
                value["sampling"]
            )
        )
    if "ground_truth" in value:
        import capo_bedrock_agentcore.types.ground_truth_config

        out["groundTruth"] = (
            capo_bedrock_agentcore.types.ground_truth_config._serialize_json(
                value["ground_truth"]
            )
        )
    if "redaction_configuration" in value:
        import capo_bedrock_agentcore.types.redaction_configuration

        out["redactionConfiguration"] = (
            capo_bedrock_agentcore.types.redaction_configuration._serialize_json(
                value["redaction_configuration"]
            )
        )
    return out
