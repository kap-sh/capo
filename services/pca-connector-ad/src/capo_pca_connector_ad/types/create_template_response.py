"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#CreateTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.template_arn


class CreateTemplateResponse(TypedDict, closed=True):
    template_arn: NotRequired["capo_pca_connector_ad.types.template_arn.TemplateArn"]
    """<p>If successful, the Amazon Resource Name (ARN) of the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTemplateResponse:
    out: CreateTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    return out
