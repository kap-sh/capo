"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateReviewTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.review_template_lenses
    import capo_wellarchitected.types.tag_map
    import capo_wellarchitected.types.template_description
    import capo_wellarchitected.types.template_name


class CreateReviewTemplateInput(TypedDict, closed=True):
    template_name: NotRequired["capo_wellarchitected.types.template_name.TemplateName"]
    """<p>Name of the review template.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.template_description.TemplateDescription"
    ]
    """<p>The review template description.</p>"""
    lenses: NotRequired[
        "capo_wellarchitected.types.review_template_lenses.ReviewTemplateLenses"
    ]
    """<p>Lenses applied to the review template.</p>"""
    notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    tags: NotRequired["capo_wellarchitected.types.tag_map.TagMap"]
    """<p>The tags assigned to the review template.</p>"""
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateReviewTemplateInput) -> dict:
    out: dict = {}
    if "template_name" in value:
        out["TemplateName"] = value["template_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "lenses" in value:
        import capo_wellarchitected.types.review_template_lenses

        out["Lenses"] = (
            capo_wellarchitected.types.review_template_lenses._serialize_json(
                value["lenses"]
            )
        )
    if "notes" in value:
        out["Notes"] = value["notes"]
    if "tags" in value:
        import capo_wellarchitected.types.tag_map

        out["Tags"] = capo_wellarchitected.types.tag_map._serialize_json(value["tags"])
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    return out
