"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultContentColumn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.retrieval_result_content_column_type


class RetrievalResultContentColumn(TypedDict, closed=True):
    column_name: NotRequired["str"]
    """<p>The name of the column.</p>"""
    column_value: NotRequired["str"]
    """<p>The value in the column.</p>"""
    type: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_result_content_column_type.RetrievalResultContentColumnType"
    ]
    """<p>The data type of the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultContentColumn:
    out: RetrievalResultContentColumn = {}  # type: ignore[typeddict-item]
    if data.get("columnName") is not None:
        out["column_name"] = data["columnName"]
    if data.get("columnValue") is not None:
        out["column_value"] = data["columnValue"]
    if data.get("type") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_content_column_type

        out["type"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_content_column_type._deserialize_json(
                data["type"]
            )
        )
    return out
