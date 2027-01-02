"""Generated from Smithy shape ``com.amazonaws.licensemanager#CheckoutBorrowLicenseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.entitlement_data_list
    import capo_license_manager.types.iso8601_date_time
    import capo_license_manager.types.metadata_list
    import capo_license_manager.types.signed_token
    import capo_license_manager.types.string


class CheckoutBorrowLicenseResponse(TypedDict, closed=True):
    license_arn: NotRequired["capo_license_manager.types.arn.Arn"]
    """<p>Amazon Resource Name (ARN) of the license.</p>"""
    license_consumption_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>License consumption token.</p>"""
    entitlements_allowed: NotRequired[
        "capo_license_manager.types.entitlement_data_list.EntitlementDataList"
    ]
    """<p>Allowed license entitlements.</p>"""
    node_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Node ID.</p>"""
    signed_token: NotRequired["capo_license_manager.types.signed_token.SignedToken"]
    """<p>Signed token.</p>"""
    issued_at: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>Date and time at which the license checkout is issued.</p>"""
    expiration: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>Date and time at which the license checkout expires.</p>"""
    checkout_metadata: NotRequired[
        "capo_license_manager.types.metadata_list.MetadataList"
    ]
    """<p>Information about constraints.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CheckoutBorrowLicenseResponse:
    out: CheckoutBorrowLicenseResponse = {}  # type: ignore[typeddict-item]
    if data.get("LicenseArn") is not None:
        out["license_arn"] = data["LicenseArn"]
    if data.get("LicenseConsumptionToken") is not None:
        out["license_consumption_token"] = data["LicenseConsumptionToken"]
    if data.get("EntitlementsAllowed") is not None:
        import capo_license_manager.types.entitlement_data_list

        out["entitlements_allowed"] = (
            capo_license_manager.types.entitlement_data_list._deserialize_aws_json_1_1(
                data["EntitlementsAllowed"]
            )
        )
    if data.get("NodeId") is not None:
        out["node_id"] = data["NodeId"]
    if data.get("SignedToken") is not None:
        out["signed_token"] = data["SignedToken"]
    if data.get("IssuedAt") is not None:
        out["issued_at"] = data["IssuedAt"]
    if data.get("Expiration") is not None:
        out["expiration"] = data["Expiration"]
    if data.get("CheckoutMetadata") is not None:
        import capo_license_manager.types.metadata_list

        out["checkout_metadata"] = (
            capo_license_manager.types.metadata_list._deserialize_aws_json_1_1(
                data["CheckoutMetadata"]
            )
        )
    return out
