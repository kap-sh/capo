"""Generated from Smithy shape ``com.amazonaws.accountaccess#CreateEntitlementRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_account_access.types.application_arn
    import capo_account_access.types.entitlement


class CreateEntitlementRequest(TypedDict, closed=True):
    application_arn: "capo_account_access.types.application_arn.ApplicationArn"
    """<p>Specifies the ARN of the application to create the entitlement for.</p>"""
    entitlement: "capo_account_access.types.entitlement.Entitlement"
    """<p>Specifies the entitlement configuration, including the principal and the IAM role to grant access to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEntitlementRequest) -> dict:
    out: dict = {}
    out["applicationArn"] = value["application_arn"]
    import capo_account_access.types.entitlement

    out["entitlement"] = capo_account_access.types.entitlement._serialize_json(
        value["entitlement"]
    )
    return out
