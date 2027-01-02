"""Generated from Smithy shape ``com.amazonaws.accountaccess#GetEntitlementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_account_access.types.application_arn
    import capo_account_access.types.date_time
    import capo_account_access.types.entitlement_details


class GetEntitlementResponse(TypedDict, closed=True):
    application_arn: "capo_account_access.types.application_arn.ApplicationArn"
    """<p>The ARN of the application that the entitlement belongs to.</p>"""
    entitlement_id: "str"
    """<p>The unique identifier of the entitlement.</p>"""
    entitlement: "capo_account_access.types.entitlement_details.EntitlementDetails"
    """<p>The entitlement details, including the principal, IAM role, and target account.</p>"""
    created_at: "capo_account_access.types.date_time.DateTime"
    """<p>The date and time when the entitlement was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEntitlementResponse:
    out: GetEntitlementResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    else:
        out["application_arn"] = ""
    if data.get("entitlementId") is not None:
        out["entitlement_id"] = data["entitlementId"]
    else:
        out["entitlement_id"] = ""
    if data.get("entitlement") is not None:
        import capo_account_access.types.entitlement_details

        out["entitlement"] = (
            capo_account_access.types.entitlement_details._deserialize_json(
                data["entitlement"]
            )
        )
    else:
        out["entitlement"] = {"$unknown": {"name": ""}}
    if data.get("createdAt") is not None:
        import capo_account_access.types.date_time

        out["created_at"] = capo_account_access.types.date_time._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
