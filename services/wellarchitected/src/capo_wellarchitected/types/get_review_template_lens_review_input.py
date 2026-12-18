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
def serialize_json(value: GetReviewTemplateLensReviewInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetReviewTemplateLensReviewInput:
    out: GetReviewTemplateLensReviewInput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    else:
        out["template_arn"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    return out
