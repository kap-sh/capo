"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListTemplateSharesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.template_arn
    import capo_wellarchitected.types.template_share_summaries


class ListTemplateSharesOutput(TypedDict, closed=True):
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""
    template_share_summaries: NotRequired[
        "capo_wellarchitected.types.template_share_summaries.TemplateShareSummaries"
    ]
    """<p>A review template share summary return object.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplateSharesOutput:
    out: ListTemplateSharesOutput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("TemplateShareSummaries") is not None:
        import capo_wellarchitected.types.template_share_summaries

        out["template_share_summaries"] = (
            capo_wellarchitected.types.template_share_summaries._deserialize_json(
                data["TemplateShareSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
