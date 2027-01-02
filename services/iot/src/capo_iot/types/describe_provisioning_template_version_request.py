"""Generated from Smithy shape ``com.amazonaws.iot#DescribeProvisioningTemplateVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.template_name
    import capo_iot.types.template_version_id


class DescribeProvisioningTemplateVersionRequest(TypedDict, closed=True):
    template_name: "capo_iot.types.template_name.TemplateName"
    """<p>The template name.</p>"""
    version_id: "capo_iot.types.template_version_id.TemplateVersionId"
    """<p>The provisioning template version ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeProvisioningTemplateVersionRequest) -> dict:
    out: dict = {}
    return out
