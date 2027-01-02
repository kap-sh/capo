"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DeleteTestTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_owned_arn


class DeleteTestTemplateRequest(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTestTemplateRequest) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    return out
