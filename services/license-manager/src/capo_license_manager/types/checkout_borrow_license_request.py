"""Generated from Smithy shape ``com.amazonaws.licensemanager#CheckoutBorrowLicenseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.client_token
    import capo_license_manager.types.digital_signature_method
    import capo_license_manager.types.entitlement_data_list
    import capo_license_manager.types.metadata_list
    import capo_license_manager.types.string


class CheckoutBorrowLicenseRequest(TypedDict, closed=True):
    license_arn: "capo_license_manager.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the license. The license must use the borrow consumption configuration.</p>"""
    entitlements: "capo_license_manager.types.entitlement_data_list.EntitlementDataList"
    """<p>License entitlements. Partial checkouts are not supported.</p>"""
    digital_signature_method: (
        "capo_license_manager.types.digital_signature_method.DigitalSignatureMethod"
    )
    """<p>Digital signature method. The possible value is JSON Web Signature (JWS) algorithm PS384. For more information, see <a href="https://tools.ietf.org/html/rfc7518#section-3.5">RFC 7518 Digital Signature with RSASSA-PSS</a>.</p>"""
    node_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Node ID.</p>"""
    checkout_metadata: NotRequired[
        "capo_license_manager.types.metadata_list.MetadataList"
    ]
    """<p>Information about constraints.</p>"""
    client_token: "capo_license_manager.types.client_token.ClientToken"
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CheckoutBorrowLicenseRequest) -> dict:
    out: dict = {}
    out["LicenseArn"] = value["license_arn"]
    import capo_license_manager.types.entitlement_data_list

    out["Entitlements"] = (
        capo_license_manager.types.entitlement_data_list._serialize_aws_json_1_1(
            value["entitlements"]
        )
    )
    import capo_license_manager.types.digital_signature_method

    out["DigitalSignatureMethod"] = (
        capo_license_manager.types.digital_signature_method._serialize_aws_json_1_1(
            value["digital_signature_method"]
        )
    )
    if "node_id" in value:
        out["NodeId"] = value["node_id"]
    if "checkout_metadata" in value:
        import capo_license_manager.types.metadata_list

        out["CheckoutMetadata"] = (
            capo_license_manager.types.metadata_list._serialize_aws_json_1_1(
                value["checkout_metadata"]
            )
        )
    out["ClientToken"] = value["client_token"]
    return out
