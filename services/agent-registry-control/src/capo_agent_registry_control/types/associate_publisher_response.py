"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociatePublisherResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.association_status
    import capo_agent_registry_control.types.public_identifier
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.status_reason


class AssociatePublisherResponse(TypedDict, closed=True):
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The Amazon Resource Name (ARN) of the associated registry record.</p>"""
    public_identifier: (
        "capo_agent_registry_control.types.public_identifier.PublicIdentifier"
    )
    """<p>The public identifier assigned to the registry record. It has the form <code>urn:air:authority:[category/...]name[:kind]</code>:</p> <ul> <li> <p> <code>authority</code> - The publisher's domain, prefixed by the subdomain if you specified one, in lowercase.</p> </li> <li> <p> <code>category</code> - The categories that you specified, in order, each followed by <code>/</code>. Absent if you specified none.</p> </li> <li> <p> <code>name</code> - The registry record's name.</p> </li> <li> <p> <code>kind</code> - A suffix derived from the record type: <code>mcp</code> for <code>MCP</code>, <code>agent</code> for <code>AGENT</code> and <code>CUSTOM</code>, <code>skill</code> for <code>SKILL</code>, and <code>webbot</code> for <code>WEB_BOT</code>. Gateway records have no suffix.</p> </li> </ul> <p>For example, <code>urn:air:example.com:finance-agent</code>, <code>urn:air:agents.example.com:financial/money/finance-agent</code>, and <code>urn:air:example.com:weather:mcp</code>.</p>"""
    publisher: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher that the registry record is associated with.</p>"""
    status: "capo_agent_registry_control.types.association_status.AssociationStatus"
    """<p>The status of the association. A newly created association is <code>PENDING_APPROVAL</code>. A retry with the original <code>clientToken</code> returns the association's current status, which is one of the following:</p> <ul> <li> <p> <code>PENDING_APPROVAL</code> - The association is waiting for a curator to approve or reject it.</p> </li> <li> <p> <code>APPROVED</code> - A curator approved the association.</p> </li> <li> <p> <code>REJECTED</code> - A curator rejected the association.</p> </li> <li> <p> <code>SUSPENDED</code> - The association was approved but is suspended, for example because the publisher's domain could no longer be verified. <code>statusReason</code>, when present, describes why.</p> </li> </ul>"""
    status_reason: NotRequired[
        "capo_agent_registry_control.types.status_reason.StatusReason"
    ]
    """<p>The reason for the association's current status. Present only when a reason is available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociatePublisherResponse) -> dict:
    out: dict = {}
    out["recordArn"] = value["record_arn"]
    out["publicIdentifier"] = value["public_identifier"]
    out["publisher"] = value["publisher"]
    import capo_agent_registry_control.types.association_status

    out["status"] = capo_agent_registry_control.types.association_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> AssociatePublisherResponse:
    out: AssociatePublisherResponse = {}  # type: ignore[typeddict-item]
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    if data.get("publicIdentifier") is not None:
        out["public_identifier"] = data["publicIdentifier"]
    else:
        out["public_identifier"] = ""
    if data.get("publisher") is not None:
        out["publisher"] = data["publisher"]
    else:
        out["publisher"] = ""
    if data.get("status") is not None:
        import capo_agent_registry_control.types.association_status

        out["status"] = (
            capo_agent_registry_control.types.association_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_agent_registry_control.types.association_status.AssociationStatus", ""
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out


def redact_sensitive(value: AssociatePublisherResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_reason" in value:
        out["status_reason"] = "*** Sensitive Data Redacted ***"
    return out
