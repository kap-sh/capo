"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateTestTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.entity_description
    import capo_resiliencehubv2.types.service_owned_arn


class UpdateTestTemplateRequest(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The Amazon Resource Name (ARN) of the test template to update.</p>"""
    description: NotRequired[
        "capo_resiliencehubv2.types.entity_description.EntityDescription"
    ]
    """<p>The new description of the test template.</p>"""
    sharing_enabled: NotRequired["bool"]
    """<p>Specifies whether you share the test template with your organization. To enable sharing, you must be the delegated administrator or the management account of your organization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateTestTemplateRequest) -> dict:
    out: dict = {}
    out["testTemplateArn"] = value["test_template_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "sharing_enabled" in value:
        out["sharingEnabled"] = value["sharing_enabled"]
    return out


def deserialize_json(data: dict) -> UpdateTestTemplateRequest:
    out: UpdateTestTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("sharingEnabled") is not None:
        out["sharing_enabled"] = data["sharingEnabled"]
    return out
