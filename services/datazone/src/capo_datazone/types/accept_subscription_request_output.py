"""Generated from Smithy shape ``com.amazonaws.datazone#AcceptSubscriptionRequestOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.decision_comment
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_forms
    import capo_datazone.types.request_reason
    import capo_datazone.types.subscribed_listings
    import capo_datazone.types.subscribed_location
    import capo_datazone.types.subscribed_principals
    import capo_datazone.types.subscription_id
    import capo_datazone.types.subscription_request_id
    import capo_datazone.types.subscription_request_status
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class AcceptSubscriptionRequestOutput(TypedDict, closed=True):
    id: "capo_datazone.types.subscription_request_id.SubscriptionRequestId"
    """<p>The identifier of the subscription request.</p>"""
    created_by: "capo_datazone.types.created_by.CreatedBy"
    """<p>Specifies the Amazon DataZone user that accepted the specified subscription request.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>Specifies the Amazon DataZone user who updated the subscription request.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The unique identifier of the Amazon DataZone domain where the specified subscription request was accepted.</p>"""
    status: "capo_datazone.types.subscription_request_status.SubscriptionRequestStatus"
    """<p>Specifies the status of the subscription request.</p>"""
    created_at: "capo_datazone.types.created_at.CreatedAt"
    """<p>The timestamp that specifies when the subscription request was accepted.</p>"""
    updated_at: "capo_datazone.types.updated_at.UpdatedAt"
    """<p>Specifies the timestamp when subscription request was updated.</p>"""
    request_reason: "capo_datazone.types.request_reason.RequestReason"
    """<p>Specifies the reason for requesting a subscription to the asset.</p>"""
    subscribed_principals: (
        "capo_datazone.types.subscribed_principals.SubscribedPrincipals"
    )
    """<p>Specifies the Amazon DataZone users who are subscribed to the asset specified in the subscription request.</p>"""
    subscribed_listings: "capo_datazone.types.subscribed_listings.SubscribedListings"
    """<p>Specifies the asset for which the subscription request was created.</p>"""
    reviewer_id: NotRequired["str"]
    """<p>Specifes the ID of the Amazon DataZone user who reviewed the subscription request.</p>"""
    decision_comment: NotRequired[
        "capo_datazone.types.decision_comment.DecisionComment"
    ]
    """<p>Specifies the reason for accepting the subscription request.</p>"""
    existing_subscription_id: NotRequired[
        "capo_datazone.types.subscription_id.SubscriptionId"
    ]
    """<p>The ID of the existing subscription.</p>"""
    metadata_forms: NotRequired["capo_datazone.types.metadata_forms.MetadataForms"]
    """<p>The metadata form in the subscription request.</p>"""
    default_subscribed_location: NotRequired[
        "capo_datazone.types.subscribed_location.SubscribedLocation"
    ]
    """<p>The default location in which subscription grants for this subscription request are fulfilled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AcceptSubscriptionRequestOutput:
    out: AcceptSubscriptionRequestOutput = {}  # type: ignore[typeddict-item]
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
        import capo_datazone.types.subscription_request_status

        out["status"] = (
            capo_datazone.types.subscription_request_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_datazone.types.subscription_request_status.SubscriptionRequestStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_datazone.types.updated_at

        out["updated_at"] = capo_datazone.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("requestReason") is not None:
        out["request_reason"] = data["requestReason"]
    else:
        out["request_reason"] = ""
    if data.get("subscribedPrincipals") is not None:
        import capo_datazone.types.subscribed_principals

        out["subscribed_principals"] = (
            capo_datazone.types.subscribed_principals._deserialize_json(
                data["subscribedPrincipals"]
            )
        )
    else:
        out["subscribed_principals"] = []
    if data.get("subscribedListings") is not None:
        import capo_datazone.types.subscribed_listings

        out["subscribed_listings"] = (
            capo_datazone.types.subscribed_listings._deserialize_json(
                data["subscribedListings"]
            )
        )
    else:
        out["subscribed_listings"] = []
    if data.get("reviewerId") is not None:
        out["reviewer_id"] = data["reviewerId"]
    if data.get("decisionComment") is not None:
        out["decision_comment"] = data["decisionComment"]
    if data.get("existingSubscriptionId") is not None:
        out["existing_subscription_id"] = data["existingSubscriptionId"]
    if data.get("metadataForms") is not None:
        import capo_datazone.types.metadata_forms

        out["metadata_forms"] = capo_datazone.types.metadata_forms._deserialize_json(
            data["metadataForms"]
        )
    if data.get("defaultSubscribedLocation") is not None:
        import capo_datazone.types.subscribed_location

        out["default_subscribed_location"] = (
            capo_datazone.types.subscribed_location._deserialize_json(
                data["defaultSubscribedLocation"]
            )
        )
    return out


def _redact_sensitive(value: AcceptSubscriptionRequestOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request_reason" in value:
        out["request_reason"] = "*** Sensitive Data Redacted ***"
    if "subscribed_principals" in value:
        import capo_datazone.types.subscribed_principals

        out["subscribed_principals"] = (
            capo_datazone.types.subscribed_principals._redact_sensitive(
                value["subscribed_principals"]
            )
        )
    if "subscribed_listings" in value:
        import capo_datazone.types.subscribed_listings

        out["subscribed_listings"] = (
            capo_datazone.types.subscribed_listings._redact_sensitive(
                value["subscribed_listings"]
            )
        )
    if "decision_comment" in value:
        out["decision_comment"] = "*** Sensitive Data Redacted ***"
    if "metadata_forms" in value:
        import capo_datazone.types.metadata_forms

        out["metadata_forms"] = capo_datazone.types.metadata_forms._redact_sensitive(
            value["metadata_forms"]
        )
    return out
