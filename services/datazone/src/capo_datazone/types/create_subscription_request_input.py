"""Generated from Smithy shape ``com.amazonaws.datazone#CreateSubscriptionRequestInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.accepted_asset_scopes
    import capo_datazone.types.asset_permissions
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_form_inputs
    import capo_datazone.types.request_reason
    import capo_datazone.types.subscribed_listing_inputs
    import capo_datazone.types.subscribed_location
    import capo_datazone.types.subscribed_principal_inputs


class CreateSubscriptionRequestInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which the subscription request is created.</p>"""
    subscribed_principals: (
        "capo_datazone.types.subscribed_principal_inputs.SubscribedPrincipalInputs"
    )
    """<p>The Amazon DataZone principals for whom the subscription request is created.</p>"""
    subscribed_listings: (
        "capo_datazone.types.subscribed_listing_inputs.SubscribedListingInputs"
    )
    """<p>The published asset for which the subscription grant is to be created.</p>"""
    request_reason: "capo_datazone.types.request_reason.RequestReason"
    """<p>The reason for the subscription request.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.</p>"""
    metadata_forms: NotRequired[
        "capo_datazone.types.metadata_form_inputs.MetadataFormInputs"
    ]
    """<p>The metadata form included in the subscription request.</p>"""
    asset_permissions: NotRequired[
        "capo_datazone.types.asset_permissions.AssetPermissions"
    ]
    """<p>The asset permissions of the subscription request.</p>"""
    asset_scopes: NotRequired[
        "capo_datazone.types.accepted_asset_scopes.AcceptedAssetScopes"
    ]
    """<p>The asset scopes of the subscription request.</p>"""
    default_subscribed_location: NotRequired[
        "capo_datazone.types.subscribed_location.SubscribedLocation"
    ]
    """<p>The default location in which subscription grants for this subscription request are fulfilled. If you don't specify a location, grants are fulfilled in place, in the same account and Region as the published resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSubscriptionRequestInput) -> dict:
    out: dict = {}
    import capo_datazone.types.subscribed_principal_inputs

    out["subscribedPrincipals"] = (
        capo_datazone.types.subscribed_principal_inputs._serialize_json(
            value["subscribed_principals"]
        )
    )
    import capo_datazone.types.subscribed_listing_inputs

    out["subscribedListings"] = (
        capo_datazone.types.subscribed_listing_inputs._serialize_json(
            value["subscribed_listings"]
        )
    )
    out["requestReason"] = value["request_reason"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "metadata_forms" in value:
        import capo_datazone.types.metadata_form_inputs

        out["metadataForms"] = capo_datazone.types.metadata_form_inputs._serialize_json(
            value["metadata_forms"]
        )
    if "asset_permissions" in value:
        import capo_datazone.types.asset_permissions

        out["assetPermissions"] = capo_datazone.types.asset_permissions._serialize_json(
            value["asset_permissions"]
        )
    if "asset_scopes" in value:
        import capo_datazone.types.accepted_asset_scopes

        out["assetScopes"] = capo_datazone.types.accepted_asset_scopes._serialize_json(
            value["asset_scopes"]
        )
    if "default_subscribed_location" in value:
        import capo_datazone.types.subscribed_location

        out["defaultSubscribedLocation"] = (
            capo_datazone.types.subscribed_location._serialize_json(
                value["default_subscribed_location"]
            )
        )
    return out


def _redact_sensitive(value: CreateSubscriptionRequestInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request_reason" in value:
        out["request_reason"] = "*** Sensitive Data Redacted ***"
    if "metadata_forms" in value:
        import capo_datazone.types.metadata_form_inputs

        out["metadata_forms"] = (
            capo_datazone.types.metadata_form_inputs._redact_sensitive(
                value["metadata_forms"]
            )
        )
    return out
