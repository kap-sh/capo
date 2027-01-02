"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GatewayFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.target_path_list


class GatewayFilter(TypedDict, closed=True):
    target_paths: NotRequired[
        "capo_bedrock_agentcore.types.target_path_list.TargetPathList"
    ]
    """<p>A list of target path patterns to include in the A/B test.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GatewayFilter) -> dict:
    out: dict = {}
    if "target_paths" in value:
        import capo_bedrock_agentcore.types.target_path_list

        out["targetPaths"] = (
            capo_bedrock_agentcore.types.target_path_list._serialize_json(
                value["target_paths"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GatewayFilter:
    out: GatewayFilter = {}  # type: ignore[typeddict-item]
    if data.get("targetPaths") is not None:
        import capo_bedrock_agentcore.types.target_path_list

        out["target_paths"] = (
            capo_bedrock_agentcore.types.target_path_list._deserialize_json(
                data["targetPaths"]
            )
        )
    return out
