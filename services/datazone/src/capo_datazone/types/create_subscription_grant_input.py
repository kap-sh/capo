"""Generated from Smithy shape ``com.amazonaws.datazone#CreateSubscriptionGrantInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_target_names
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_id
    import capo_datazone.types.granted_entity_input
    import capo_datazone.types.subscribed_location
    import capo_datazone.types.subscribed_principal_input
    import capo_datazone.types.subscription_target_id


class CreateSubscriptionGrantInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the subscription grant is created.</p>"""
    environment_identifier: "capo_datazone.types.environment_id.EnvironmentId"
    """<p>The ID of the environment in which the subscription grant is created.</p>"""
    subscription_target_identifier: NotRequired[
        "capo_datazone.types.subscription_target_id.SubscriptionTargetId"
    ]
    """<p>The ID of the subscription target for which the subscription grant is created.</p>"""
    granted_entity: "capo_datazone.types.granted_entity_input.GrantedEntityInput"
    """<p>The entity to which the subscription is to be granted.</p>"""
    asset_target_names: NotRequired[
        "capo_datazone.types.asset_target_names.AssetTargetNames"
    ]
    """<p>The names of the assets for which the subscription grant is created.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.</p>"""
    subscribed_principal: NotRequired[
        "capo_datazone.types.subscribed_principal_input.SubscribedPrincipalInput"
    ]
    """<p>The principal to which the subscription grant is given.</p>"""
    subscribed_location: NotRequired[
        "capo_datazone.types.subscribed_location.SubscribedLocation"
    ]
    """<p>The location in which the subscription grant is fulfilled. If you don't specify a location, the grant is fulfilled in place, in the same account and Region as the published resource. If you specify a location, you must provide both the account ID and the Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSubscriptionGrantInput) -> dict:
    out: dict = {}
    out["environmentIdentifier"] = value["environment_identifier"]
    if "subscription_target_identifier" in value:
        out["subscriptionTargetIdentifier"] = value["subscription_target_identifier"]
    import capo_datazone.types.granted_entity_input

    out["grantedEntity"] = capo_datazone.types.granted_entity_input._serialize_json(
        value["granted_entity"]
    )
    if "asset_target_names" in value:
        import capo_datazone.types.asset_target_names

        out["assetTargetNames"] = (
            capo_datazone.types.asset_target_names._serialize_json(
                value["asset_target_names"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "subscribed_principal" in value:
        import capo_datazone.types.subscribed_principal_input

        out["subscribedPrincipal"] = (
            capo_datazone.types.subscribed_principal_input._serialize_json(
                value["subscribed_principal"]
            )
        )
    if "subscribed_location" in value:
        import capo_datazone.types.subscribed_location

        out["subscribedLocation"] = (
            capo_datazone.types.subscribed_location._serialize_json(
                value["subscribed_location"]
            )
        )
    return out
