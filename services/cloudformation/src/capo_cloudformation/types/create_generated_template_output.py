"""Generated from Smithy shape ``com.amazonaws.cloudformation#CreateGeneratedTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.generated_template_id


class CreateGeneratedTemplateOutput(TypedDict, closed=True):
    generated_template_id: NotRequired[
        "capo_cloudformation.types.generated_template_id.GeneratedTemplateId"
    ]
    """<p>The ID of the generated template.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateGeneratedTemplateOutput:
    out: CreateGeneratedTemplateOutput = {}  # type: ignore[typeddict-item]
    child_generated_template_id = el.find("GeneratedTemplateId")
    if child_generated_template_id is not None:
        out["generated_template_id"] = str(child_generated_template_id.text or "")
    return out
