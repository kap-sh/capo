"""Generated from Smithy shape ``com.amazonaws.proton#GetTemplateSyncStatusInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name
    import capo_proton.types.template_type
    import capo_proton.types.template_version_part


class GetTemplateSyncStatusInput(TypedDict, closed=True):
    template_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The template name.</p>"""
    template_type: "capo_proton.types.template_type.TemplateType"
    """<p>The template type.</p>"""
    template_version: "capo_proton.types.template_version_part.TemplateVersionPart"
    """<p>The template major version.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetTemplateSyncStatusInput) -> dict:
    out: dict = {}
    out["templateName"] = value["template_name"]
    out["templateType"] = value["template_type"]
    out["templateVersion"] = value["template_version"]
    return out
