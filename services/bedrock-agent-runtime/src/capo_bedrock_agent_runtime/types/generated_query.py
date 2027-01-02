"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GeneratedQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.generated_query_type


class GeneratedQuery(TypedDict, closed=True):
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.generated_query_type.GeneratedQueryType"
    ]
    """<p>The type of transformed query.</p>"""
    sql: NotRequired["str"]
    """<p>An SQL query that corresponds to the natural language query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GeneratedQuery:
    out: GeneratedQuery = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.generated_query_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.generated_query_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("sql") is not None:
        out["sql"] = data["sql"]
    return out
