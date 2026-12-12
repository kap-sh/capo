"""Generated from Smithy shape ``com.amazonaws.datazone#SubscriptionRequestSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.decision_comment
    import capo_datazone.types.domain_id
    import capo_datazone.types.metadata_forms_summary
    import capo_datazone.types.request_reason
    import capo_datazone.types.subscribed_listings
    import capo_datazone.types.subscribed_location
    import capo_datazone.types.subscribed_principals
    import capo_datazone.types.subscription_id
    import capo_datazone.types.subscription_request_id
    import capo_datazone.types.subscription_request_status
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class SubscriptionRequestSummary(TypedDict, closed=True):
    id: "capo_datazone.types.subscription_request_id.SubscriptionRequestId"
    """<p>The identifier of the subscription request.</p>"""
    created_by: "capo_datazone.types.created_by.CreatedBy"
    """<p>The Amazon DataZone user who created the subscription request.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The identifier of the Amazon DataZone user who updated the subscription request.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which a subscription request exists.</p>"""
    status: "capo_datazone.types.subscription_request_status.SubscriptionRequestStatus"
    """<p>The status of the subscription request.</p>"""
    created_at: "capo_datazone.types.created_at.CreatedAt"
    """<p>The timestamp of when a subscription request was created.</p>"""
    updated_at: "capo_datazone.types.updated_at.UpdatedAt"
    """<p>The timestamp of when the subscription request was updated.</p>"""
    request_reason: "capo_datazone.types.request_reason.RequestReason"
    """<p>The reason for the subscription request.</p>"""
    subscribed_principals: (
        "capo_datazone.types.subscribed_principals.SubscribedPrincipals"
    )
    """<p>The principals included in the subscription request. </p>"""
    subscribed_listings: "capo_datazone.types.subscribed_listings.SubscribedListings"
    """<p>The listings included in the subscription request.</p>"""
    reviewer_id: NotRequired["str"]
    """<p>The identifier of the subscription request reviewer.</p>"""
    decision_comment: NotRequired[
        "capo_datazone.types.decision_comment.DecisionComment"
    ]
    """<p>The decision comment of the subscription request.</p>"""
    existing_subscription_id: NotRequired[
        "capo_datazone.types.subscription_id.SubscriptionId"
    ]
    """<p>The ID of the existing subscription.</p>"""
    metadata_forms_summary: NotRequired[
        "capo_datazone.types.metadata_forms_summary.MetadataFormsSummary"
    ]
    """<p>The summary of the metadata forms.</p>"""
    default_subscribed_location: NotRequired[
        "capo_datazone.types.subscribed_location.SubscribedLocation"
    ]
    """<p>The default location in which subscription grants for this subscription request are fulfilled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionRequestSummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["createdBy"] = value["created_by"]
    if "updated_by" in value:
        out["updatedBy"] = value["updated_by"]
    out["domainId"] = value["domain_id"]
    import capo_datazone.types.subscription_request_status

    out["status"] = capo_datazone.types.subscription_request_status.serialize_json(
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
    out["requestReason"] = value["request_reason"]
    import capo_datazone.types.subscribed_principals

    out["subscribedPrincipals"] = (
        capo_datazone.types.subscribed_principals.serialize_json(
            value["subscribed_principals"]
        )
    )
    import capo_datazone.types.subscribed_listings

    out["subscribedListings"] = capo_datazone.types.subscribed_listings.serialize_json(
        value["subscribed_listings"]
    )
    if "reviewer_id" in value:
        out["reviewerId"] = value["reviewer_id"]
    if "decision_comment" in value:
        out["decisionComment"] = value["decision_comment"]
    if "existing_subscription_id" in value:
        out["existingSubscriptionId"] = value["existing_subscription_id"]
    if "metadata_forms_summary" in value:
        import capo_datazone.types.metadata_forms_summary

        out["metadataFormsSummary"] = (
            capo_datazone.types.metadata_forms_summary.serialize_json(
                value["metadata_forms_summary"]
            )
        )
    if "default_subscribed_location" in value:
        import capo_datazone.types.subscribed_location

        out["defaultSubscribedLocation"] = (
            capo_datazone.types.subscribed_location.serialize_json(
                value["default_subscribed_location"]
            )
        )
    return out


def deserialize_json(data: dict) -> SubscriptionRequestSummary:
    out: SubscriptionRequestSummary = {}  # type: ignore[typeddict-item]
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
            capo_datazone.types.subscription_request_status.deserialize_json(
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
    if data.get("requestReason") is not None:
        out["request_reason"] = data["requestReason"]
    else:
        out["request_reason"] = ""
    if data.get("subscribedPrincipals") is not None:
        import capo_datazone.types.subscribed_principals

        out["subscribed_principals"] = (
            capo_datazone.types.subscribed_principals.deserialize_json(
                data["subscribedPrincipals"]
            )
        )
    else:
        out["subscribed_principals"] = []
    if data.get("subscribedListings") is not None:
        import capo_datazone.types.subscribed_listings

        out["subscribed_listings"] = (
            capo_datazone.types.subscribed_listings.deserialize_json(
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
    if data.get("metadataFormsSummary") is not None:
        import capo_datazone.types.metadata_forms_summary

        out["metadata_forms_summary"] = (
            capo_datazone.types.metadata_forms_summary.deserialize_json(
                data["metadataFormsSummary"]
            )
        )
    if data.get("defaultSubscribedLocation") is not None:
        import capo_datazone.types.subscribed_location

        out["default_subscribed_location"] = (
            capo_datazone.types.subscribed_location.deserialize_json(
                data["defaultSubscribedLocation"]
            )
        )
    return out


def redact_sensitive(value: SubscriptionRequestSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request_reason" in value:
        out["request_reason"] = "*** Sensitive Data Redacted ***"
    if "subscribed_principals" in value:
        import capo_datazone.types.subscribed_principals

        out["subscribed_principals"] = (
            capo_datazone.types.subscribed_principals.redact_sensitive(
                value["subscribed_principals"]
            )
        )
    if "subscribed_listings" in value:
        import capo_datazone.types.subscribed_listings

        out["subscribed_listings"] = (
            capo_datazone.types.subscribed_listings.redact_sensitive(
                value["subscribed_listings"]
            )
        )
    if "decision_comment" in value:
        out["decision_comment"] = "*** Sensitive Data Redacted ***"
    if "metadata_forms_summary" in value:
        import capo_datazone.types.metadata_forms_summary

        out["metadata_forms_summary"] = (
            capo_datazone.types.metadata_forms_summary.redact_sensitive(
                value["metadata_forms_summary"]
            )
        )
    return out
