"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetReviewTemplateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.template_arn


class GetReviewTemplateInput(TypedDict, closed=True):
    template_arn: "capo_wellarchitected.types.template_arn.TemplateArn"
    """<p>The review template ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetReviewTemplateInput) -> dict:
    out: dict = {}
    return out
