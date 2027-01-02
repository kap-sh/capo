"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#SessionMetadataShape``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ground_truth_source
    import capo_bedrock_agentcore.types.string_map


class SessionMetadataShape(TypedDict, closed=True):
    session_id: "str"
    """<p>The unique identifier of the session this metadata applies to.</p>"""
    test_scenario_id: NotRequired["str"]
    """<p>An optional test scenario identifier for categorizing and tracking evaluation results.</p>"""
    ground_truth: NotRequired[
        "capo_bedrock_agentcore.types.ground_truth_source.GroundTruthSource"
    ]
    """<p>The ground truth data for this session, including expected responses and assertions.</p>"""
    metadata: NotRequired["capo_bedrock_agentcore.types.string_map.StringMap"]
    """<p>Additional key-value metadata associated with this session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SessionMetadataShape) -> dict:
    out: dict = {}
    out["sessionId"] = value["session_id"]
    if "test_scenario_id" in value:
        out["testScenarioId"] = value["test_scenario_id"]
    if "ground_truth" in value:
        import capo_bedrock_agentcore.types.ground_truth_source

        out["groundTruth"] = (
            capo_bedrock_agentcore.types.ground_truth_source._serialize_json(
                value["ground_truth"]
            )
        )
    if "metadata" in value:
        import capo_bedrock_agentcore.types.string_map

        out["metadata"] = capo_bedrock_agentcore.types.string_map._serialize_json(
            value["metadata"]
        )
    return out
