"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#QueryTransformationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.query_transformation_type


class QueryTransformationConfiguration(TypedDict, closed=True):
    type: "capo_bedrock_agent_runtime.types.query_transformation_type.QueryTransformationType"
    """<p>The type of transformation to apply to the prompt.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QueryTransformationConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.query_transformation_type

    out["type"] = (
        capo_bedrock_agent_runtime.types.query_transformation_type._serialize_json(
            value["type"]
        )
    )
    return out
