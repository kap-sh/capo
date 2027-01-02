"""Generated from Smithy shape ``com.amazonaws.bedrock#ListFoundationModelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.foundation_model_summary_list


class ListFoundationModelsResponse(TypedDict, closed=True):
    model_summaries: NotRequired[
        "capo_bedrock.types.foundation_model_summary_list.FoundationModelSummaryList"
    ]
    """<p>A list of Amazon Bedrock foundation models.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFoundationModelsResponse:
    out: ListFoundationModelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("modelSummaries") is not None:
        import capo_bedrock.types.foundation_model_summary_list

        out["model_summaries"] = (
            capo_bedrock.types.foundation_model_summary_list._deserialize_json(
                data["modelSummaries"]
            )
        )
    return out
