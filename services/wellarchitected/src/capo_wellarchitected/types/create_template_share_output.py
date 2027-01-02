"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateTemplateShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.share_id
    import capo_wellarchitected.types.template_arn


class CreateTemplateShareOutput(TypedDict, closed=True):
    template_arn: NotRequired["capo_wellarchitected.types.template_arn.TemplateArn"]
    """<p>The review template ARN.</p>"""
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTemplateShareOutput:
    out: CreateTemplateShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    return out
