"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.question_counts
    import capo_wellarchitected.types.review_template_lenses
    import capo_wellarchitected.types.review_template_update_status
    import capo_wellarchitected.types.share_invitation_id
    import capo_wellarchitected.types.tag_map
    import capo_wellarchitected.types.template_arn
    import capo_wellarchitected.types.template_description
    import capo_wellarchitected.types.template_name


class ReviewTemplate(TypedDict, closed=True):
    description: NotRequired[
        "capo_wellarchitected.types.template_description.TemplateDescription"
    ]
    """<p>The review template description.</p>"""
    lenses: NotRequired[
        "capo_wellarchitected.types.review_template_lenses.ReviewTemplateLenses"
    ]
    """<p>The lenses applied to the review template.</p>"""
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    question_counts: NotRequired[
        "capo_wellarchitected.types.question_counts.QuestionCounts"
    ]
    """<p>A count of how many total questions are answered and unanswered in the review template.</p>"""
    owner: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the review template was last updated.</p>"""
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""
    template_name: NotRequired["capo_wellarchitected.types.template_name.TemplateName"]
    """<p>The name of the review template.</p>"""
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>The tags assigned to the review template.</p>"""
    update_status: NotRequired[
        "capo_wellarchitected.types.review_template_update_status.ReviewTemplateUpdateStatus"
    ]
    """<p>The latest status of a review template.</p>"""
    share_invitation_id: NotRequired[
        "capo_wellarchitected.types.share_invitation_id.ShareInvitationId"
    ]
    """<p>The ID assigned to the template share invitation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReviewTemplate:
    out: ReviewTemplate = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Lenses") is not None:
        import capo_wellarchitected.types.review_template_lenses

        out["lenses"] = (
            capo_wellarchitected.types.review_template_lenses._deserialize_json(
                data["Lenses"]
            )
        )
    if data.get("Notes") is not None:
        out["notes"] = data["Notes"]
    if data.get("QuestionCounts") is not None:
        import capo_wellarchitected.types.question_counts

        out["question_counts"] = (
            capo_wellarchitected.types.question_counts._deserialize_json(
                data["QuestionCounts"]
            )
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("Tags") is not None:
        import capo_wellarchitected.types.tag_map

        out["tags"] = capo_wellarchitected.types.tag_map._deserialize_json(data["Tags"])
    if data.get("UpdateStatus") is not None:
        import capo_wellarchitected.types.review_template_update_status

        out["update_status"] = (
            capo_wellarchitected.types.review_template_update_status._deserialize_json(
                data["UpdateStatus"]
            )
        )
    if data.get("ShareInvitationId") is not None:
        out["share_invitation_id"] = data["ShareInvitationId"]
    return out
