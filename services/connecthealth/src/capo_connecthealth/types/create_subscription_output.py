"""Generated from Smithy shape ``com.amazonaws.connecthealth#CreateSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_connecthealth.types.domain_id
    import capo_connecthealth.types.subscription_arn
    import capo_connecthealth.types.subscription_id
    import capo_connecthealth.types.subscription_status


class CreateSubscriptionOutput(TypedDict, closed=True):
    domain_id: "capo_connecthealth.types.domain_id.DomainId"
    """<p/>"""
    subscription_id: "capo_connecthealth.types.subscription_id.SubscriptionId"
    """<p/>"""
    arn: "capo_connecthealth.types.subscription_arn.SubscriptionArn"
    """<p/>"""
    status: "capo_connecthealth.types.subscription_status.SubscriptionStatus"
    """<p/>"""
    created_at: "datetime.datetime"
    """<p/>"""
    last_updated_at: "datetime.datetime"
    """<p/>"""
    activated_at: NotRequired["datetime.datetime"]
    """<p/>"""
    deactivated_at: NotRequired["datetime.datetime"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSubscriptionOutput:
    out: CreateSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("subscriptionId") is not None:
        out["subscription_id"] = data["subscriptionId"]
    else:
        out["subscription_id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("status") is not None:
        import capo_connecthealth.types.subscription_status

        out["status"] = capo_connecthealth.types.subscription_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connecthealth.types.subscription_status.SubscriptionStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_connecthealth.types._prelude.timestamp

        out["created_at"] = (
            capo_connecthealth.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("lastUpdatedAt") is not None:
        import capo_connecthealth.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_connecthealth.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    else:
        import datetime

        out["last_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("activatedAt") is not None:
        import capo_connecthealth.types._prelude.timestamp

        out["activated_at"] = (
            capo_connecthealth.types._prelude.timestamp._deserialize_json(
                data["activatedAt"]
            )
        )
    if data.get("deactivatedAt") is not None:
        import capo_connecthealth.types._prelude.timestamp

        out["deactivated_at"] = (
            capo_connecthealth.types._prelude.timestamp._deserialize_json(
                data["deactivatedAt"]
            )
        )
    return out
