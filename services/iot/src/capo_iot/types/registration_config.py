"""Generated from Smithy shape ``com.amazonaws.iot#RegistrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.role_arn
    import capo_iot.types.template_body
    import capo_iot.types.template_name


class RegistrationConfig(TypedDict, closed=True):
    template_body: NotRequired["capo_iot.types.template_body.TemplateBody"]
    """<p>The template body.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The ARN of the role.</p>"""
    template_name: NotRequired["capo_iot.types.template_name.TemplateName"]
    """<p>The name of the provisioning template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegistrationConfig) -> dict:
    out: dict = {}
    if "template_body" in value:
        out["templateBody"] = value["template_body"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "template_name" in value:
        out["templateName"] = value["template_name"]
    return out


def _deserialize_json(data: dict) -> RegistrationConfig:
    out: RegistrationConfig = {}  # type: ignore[typeddict-item]
    if data.get("templateBody") is not None:
        out["template_body"] = data["templateBody"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    return out
