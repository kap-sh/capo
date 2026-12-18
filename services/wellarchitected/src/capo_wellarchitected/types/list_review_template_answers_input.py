"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListReviewTemplateAnswersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.pillar_id
    import capo_wellarchitected.types.template_arn


class ListReviewTemplateAnswersInput(TypedDict, closed=True):
    template_arn: "capo_wellarchitected.types.template_arn.TemplateArn"
    """<p>The ARN of the review template.</p>"""
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    pillar_id: NotRequired["capo_wellarchitected.types.pillar_id.PillarId"]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListReviewTemplateAnswersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListReviewTemplateAnswersInput:
    out: ListReviewTemplateAnswersInput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    else:
        out["template_arn"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("PillarId") is not None:
        out["pillar_id"] = data["PillarId"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
