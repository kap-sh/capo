"""Generated from Smithy shape ``com.amazonaws.iot#CreateProvisioningTemplateVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.is_default_version
    import capo_iot.types.template_arn
    import capo_iot.types.template_name
    import capo_iot.types.template_version_id


class CreateProvisioningTemplateVersionResponse(TypedDict, closed=True):
    template_arn: NotRequired["capo_iot.types.template_arn.TemplateArn"]
    """<p>The ARN that identifies the provisioning template.</p>"""
    template_name: NotRequired["capo_iot.types.template_name.TemplateName"]
    """<p>The name of the provisioning template.</p>"""
    version_id: NotRequired["capo_iot.types.template_version_id.TemplateVersionId"]
    """<p>The version of the provisioning template.</p>"""
    is_default_version: "capo_iot.types.is_default_version.IsDefaultVersion"
    """<p>True if the provisioning template version is the default version, otherwise false.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProvisioningTemplateVersionResponse:
    out: CreateProvisioningTemplateVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("templateArn") is not None:
        out["template_arn"] = data["templateArn"]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    if data.get("isDefaultVersion") is not None:
        out["is_default_version"] = data["isDefaultVersion"]
    else:
        out["is_default_version"] = False
    return out
