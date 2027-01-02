"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#TemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.date_timestamp
    import capo_network_security_manager.types.entity_status
    import capo_network_security_manager.types.entity_version
    import capo_network_security_manager.types.has_published_version
    import capo_network_security_manager.types.template_arn
    import capo_network_security_manager.types.template_firewall_type
    import capo_network_security_manager.types.template_id
    import capo_network_security_manager.types.template_name
    import capo_network_security_manager.types.template_owner


class TemplateSummary(TypedDict, closed=True):
    template_id: "capo_network_security_manager.types.template_id.TemplateId"
    """<p>The service-generated id of the template.</p>"""
    template_arn: "capo_network_security_manager.types.template_arn.TemplateArn"
    """<p>The Amazon Resource Name (ARN) of the template.</p>"""
    template_name: "capo_network_security_manager.types.template_name.TemplateName"
    """<p>The name of the template.</p>"""
    template_owner: NotRequired[
        "capo_network_security_manager.types.template_owner.TemplateOwner"
    ]
    """<p>The owner of the template. Valid values:</p> <ul> <li> <p> <code>CUSTOMER</code> – The template is in your account.</p> </li> <li> <p> <code>AWS</code> – The template is an AWS managed template.</p> </li> </ul>"""
    status: NotRequired[
        "capo_network_security_manager.types.entity_status.EntityStatus"
    ]
    """<p>The current status of the resource: <code>DRAFT</code> (unpublished, editable) or <code>ACTIVE</code> (published, in use).</p>"""
    version: NotRequired[
        "capo_network_security_manager.types.entity_version.EntityVersion"
    ]
    """<p>The version of the resource.</p>"""
    has_published_version: NotRequired[
        "capo_network_security_manager.types.has_published_version.HasPublishedVersion"
    ]
    """<p>Specifies whether a published version of the resource exists.</p>"""
    firewall_type: NotRequired[
        "capo_network_security_manager.types.template_firewall_type.TemplateFirewallType"
    ]
    """<p>The firewall type associated with the resource.</p>"""
    updated_at: NotRequired[
        "capo_network_security_manager.types.date_timestamp.DateTimestamp"
    ]
    """<p>The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TemplateSummary:
    out: TemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    else:
        out["template_id"] = ""
    if data.get("templateArn") is not None:
        out["template_arn"] = data["templateArn"]
    else:
        out["template_arn"] = ""
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    else:
        out["template_name"] = ""
    if data.get("templateOwner") is not None:
        import capo_network_security_manager.types.template_owner

        out["template_owner"] = (
            capo_network_security_manager.types.template_owner._deserialize_json(
                data["templateOwner"]
            )
        )
    if data.get("status") is not None:
        import capo_network_security_manager.types.entity_status

        out["status"] = (
            capo_network_security_manager.types.entity_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("hasPublishedVersion") is not None:
        out["has_published_version"] = data["hasPublishedVersion"]
    if data.get("firewallType") is not None:
        import capo_network_security_manager.types.template_firewall_type

        out["firewall_type"] = (
            capo_network_security_manager.types.template_firewall_type._deserialize_json(
                data["firewallType"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_network_security_manager.types.date_timestamp

        out["updated_at"] = (
            capo_network_security_manager.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
