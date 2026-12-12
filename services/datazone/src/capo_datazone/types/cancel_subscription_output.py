"""Generated from Smithy shape ``com.amazonaws.datazone#CancelSubscriptionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_datazone.errors import DeserializationError

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.subscribed_listing
    import capo_datazone.types.subscribed_location
    import capo_datazone.types.subscribed_principal
    import capo_datazone.types.subscription_id
    import capo_datazone.types.subscription_request_id
    import capo_datazone.types.subscription_status
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class CancelSubscriptionOutput(TypedDict, closed=True):
    id: "capo_datazone.types.subscription_id.SubscriptionId"
    """<p>The identifier of the subscription.</p>"""
    created_by: "capo_datazone.types.created_by.CreatedBy"
    """<p>Specifies the Amazon DataZone user who is cancelling the subscription.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The Amazon DataZone user that cancelled the subscription.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The unique identifier of the Amazon DataZone domain where the subscription is being cancelled.</p>"""
    status: "capo_datazone.types.subscription_status.SubscriptionStatus"
    """<p>The status of the request to cancel the subscription.</p>"""
    created_at: "capo_datazone.types.created_at.CreatedAt"
    """<p>The timestamp that specifies when the request to cancel the subscription was created.</p>"""
    updated_at: "capo_datazone.types.updated_at.UpdatedAt"
    """<p>The timestamp that specifies when the subscription was cancelled.</p>"""
    subscribed_principal: "capo_datazone.types.subscribed_principal.SubscribedPrincipal"
    """<p>The Amazon DataZone user who is made a subscriber to the specified asset by the subscription that is being cancelled.</p>"""
    subscribed_listing: "capo_datazone.types.subscribed_listing.SubscribedListing"
    """<p>The asset to which a subscription is being cancelled.</p>"""
    subscription_request_id: NotRequired[
        "capo_datazone.types.subscription_request_id.SubscriptionRequestId"
    ]
    """<p>The unique ID of the subscripton request for the subscription that is being cancelled.</p>"""
    retain_permissions: NotRequired["bool"]
    """<p>Specifies whether the permissions to the asset are retained after the subscription is cancelled.</p>"""
    default_subscribed_location: NotRequired[
        "capo_datazone.types.subscribed_location.SubscribedLocation"
    ]
    """<p>The default location in which grants for this subscription are fulfilled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CancelSubscriptionOutput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["createdBy"] = value["created_by"]
    if "updated_by" in value:
        out["updatedBy"] = value["updated_by"]
    out["domainId"] = value["domain_id"]
    import capo_datazone.types.subscription_status

    out["status"] = capo_datazone.types.subscription_status.serialize_json(
        value["status"]
    )
    import capo_datazone.types.created_at

    out["createdAt"] = capo_datazone.types.created_at.serialize_json(
        value["created_at"]
    )
    import capo_datazone.types.updated_at

    out["updatedAt"] = capo_datazone.types.updated_at.serialize_json(
        value["updated_at"]
    )
    import capo_datazone.types.subscribed_principal

    out["subscribedPrincipal"] = (
        capo_datazone.types.subscribed_principal.serialize_json(
            value["subscribed_principal"]
        )
    )
    import capo_datazone.types.subscribed_listing

    out["subscribedListing"] = capo_datazone.types.subscribed_listing.serialize_json(
        value["subscribed_listing"]
    )
    if "subscription_request_id" in value:
        out["subscriptionRequestId"] = value["subscription_request_id"]
    if "retain_permissions" in value:
        out["retainPermissions"] = value["retain_permissions"]
    if "default_subscribed_location" in value:
        import capo_datazone.types.subscribed_location

        out["defaultSubscribedLocation"] = (
            capo_datazone.types.subscribed_location.serialize_json(
                value["default_subscribed_location"]
            )
        )
    return out


def deserialize_json(data: dict) -> CancelSubscriptionOutput:
    out: CancelSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("status") is not None:
        import capo_datazone.types.subscription_status

        out["status"] = capo_datazone.types.subscription_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_datazone.types.subscription_status.SubscriptionStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_datazone.types.updated_at

        out["updated_at"] = capo_datazone.types.updated_at.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("subscribedPrincipal") is not None:
        import capo_datazone.types.subscribed_principal

        out["subscribed_principal"] = (
            capo_datazone.types.subscribed_principal.deserialize_json(
                data["subscribedPrincipal"]
            )
        )
    else:
        out["subscribed_principal"] = {"$unknown": {"name": ""}}
    if data.get("subscribedListing") is not None:
        import capo_datazone.types.subscribed_listing

        out["subscribed_listing"] = (
            capo_datazone.types.subscribed_listing.deserialize_json(
                data["subscribedListing"]
            )
        )
    else:
        raise DeserializationError(
            "CancelSubscriptionOutput.subscribed_listing required"
        )
    if data.get("subscriptionRequestId") is not None:
        out["subscription_request_id"] = data["subscriptionRequestId"]
    if data.get("retainPermissions") is not None:
        out["retain_permissions"] = data["retainPermissions"]
    if data.get("defaultSubscribedLocation") is not None:
        import capo_datazone.types.subscribed_location

        out["default_subscribed_location"] = (
            capo_datazone.types.subscribed_location.deserialize_json(
                data["defaultSubscribedLocation"]
            )
        )
    return out


def redact_sensitive(value: CancelSubscriptionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscribed_principal" in value:
        import capo_datazone.types.subscribed_principal

        out["subscribed_principal"] = (
            capo_datazone.types.subscribed_principal.redact_sensitive(
                value["subscribed_principal"]
            )
        )
    if "subscribed_listing" in value:
        import capo_datazone.types.subscribed_listing

        out["subscribed_listing"] = (
            capo_datazone.types.subscribed_listing.redact_sensitive(
                value["subscribed_listing"]
            )
        )
    return out
