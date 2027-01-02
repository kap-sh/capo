"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetReviewTemplateLensReviewInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.template_arn


class GetReviewTemplateLensReviewInput(TypedDict, closed=True):
    template_arn: "capo_wellarchitected.types.template_arn.TemplateArn"
    """<p>The review template ARN.</p>"""
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"


# --- restJson1 ser/de ---
def _serialize_json(value: GetReviewTemplateLensReviewInput) -> dict:
    out: dict = {}
    return out
