"""Generated from Smithy shape ``com.amazonaws.appintegrations#EventIntegrationAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn
    import capo_appintegrations.types.client_association_metadata
    import capo_appintegrations.types.client_id
    import capo_appintegrations.types.event_bridge_rule_name
    import capo_appintegrations.types.name
    import capo_appintegrations.types.uuid


class EventIntegrationAssociation(TypedDict, closed=True):
    event_integration_association_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the event integration association.</p>"""
    event_integration_association_id: NotRequired[
        "capo_appintegrations.types.uuid.UUID"
    ]
    """<p>The identifier for the event integration association.</p>"""
    event_integration_name: NotRequired["capo_appintegrations.types.name.Name"]
    """<p>The name of the event integration.</p>"""
    client_id: NotRequired["capo_appintegrations.types.client_id.ClientId"]
    """<p>The identifier for the client that is associated with the event integration.</p>"""
    event_bridge_rule_name: NotRequired[
        "capo_appintegrations.types.event_bridge_rule_name.EventBridgeRuleName"
    ]
    """<p>The name of the EventBridge rule.</p>"""
    client_association_metadata: NotRequired[
        "capo_appintegrations.types.client_association_metadata.ClientAssociationMetadata"
    ]
    """<p>The metadata associated with the client.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventIntegrationAssociation:
    out: EventIntegrationAssociation = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrationAssociationArn") is not None:
        out["event_integration_association_arn"] = data[
            "EventIntegrationAssociationArn"
        ]
    if data.get("EventIntegrationAssociationId") is not None:
        out["event_integration_association_id"] = data["EventIntegrationAssociationId"]
    if data.get("EventIntegrationName") is not None:
        out["event_integration_name"] = data["EventIntegrationName"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("EventBridgeRuleName") is not None:
        out["event_bridge_rule_name"] = data["EventBridgeRuleName"]
    if data.get("ClientAssociationMetadata") is not None:
        import capo_appintegrations.types.client_association_metadata

        out["client_association_metadata"] = (
            capo_appintegrations.types.client_association_metadata._deserialize_json(
                data["ClientAssociationMetadata"]
            )
        )
    return out
