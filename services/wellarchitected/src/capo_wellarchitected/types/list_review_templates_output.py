"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListReviewTemplatesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.review_templates


class ListReviewTemplatesOutput(TypedDict, closed=True):
    review_templates: NotRequired[
        "capo_wellarchitected.types.review_templates.ReviewTemplates"
    ]
    """<p>List of review templates.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReviewTemplatesOutput:
    out: ListReviewTemplatesOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReviewTemplates") is not None:
        import capo_wellarchitected.types.review_templates

        out["review_templates"] = (
            capo_wellarchitected.types.review_templates._deserialize_json(
                data["ReviewTemplates"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
