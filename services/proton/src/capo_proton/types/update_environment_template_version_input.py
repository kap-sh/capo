"""Generated from Smithy shape ``com.amazonaws.proton#UpdateEnvironmentTemplateVersionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.description
    import capo_proton.types.resource_name
    import capo_proton.types.template_version_part
    import capo_proton.types.template_version_status


class UpdateEnvironmentTemplateVersionInput(TypedDict, closed=True):
    template_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the environment template.</p>"""
    major_version: "capo_proton.types.template_version_part.TemplateVersionPart"
    """<p>To update a major version of an environment template, include <code>major Version</code>.</p>"""
    minor_version: "capo_proton.types.template_version_part.TemplateVersionPart"
    """<p>To update a minor version of an environment template, include <code>minorVersion</code>.</p>"""
    description: NotRequired["capo_proton.types.description.Description"]
    """<p>A description of environment template version to update.</p>"""
    status: NotRequired[
        "capo_proton.types.template_version_status.TemplateVersionStatus"
    ]
    """<p>The status of the environment template minor version to update.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateEnvironmentTemplateVersionInput) -> dict:
    out: dict = {}
    out["templateName"] = value["template_name"]
    out["majorVersion"] = value["major_version"]
    out["minorVersion"] = value["minor_version"]
    if "description" in value:
        out["description"] = value["description"]
    if "status" in value:
        out["status"] = value["status"]
    return out


def _redact_sensitive(value: UpdateEnvironmentTemplateVersionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
