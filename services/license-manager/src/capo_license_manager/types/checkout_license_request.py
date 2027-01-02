"""Generated from Smithy shape ``com.amazonaws.licensemanager#CheckoutLicenseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.checkout_type
    import capo_license_manager.types.client_token
    import capo_license_manager.types.entitlement_data_list
    import capo_license_manager.types.string


class CheckoutLicenseRequest(TypedDict, closed=True):
    product_sku: "capo_license_manager.types.string.String"
    """<p>Product SKU.</p>"""
    checkout_type: "capo_license_manager.types.checkout_type.CheckoutType"
    """<p>Checkout type.</p>"""
    key_fingerprint: "capo_license_manager.types.string.String"
    """<p>Key fingerprint identifying the license.</p>"""
    entitlements: "capo_license_manager.types.entitlement_data_list.EntitlementDataList"
    """<p>License entitlements.</p>"""
    client_token: "capo_license_manager.types.client_token.ClientToken"
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    beneficiary: NotRequired["capo_license_manager.types.string.String"]
    """<p>License beneficiary.</p>"""
    node_id: NotRequired["capo_license_manager.types.string.String"]
    """<p>Node ID.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CheckoutLicenseRequest) -> dict:
    out: dict = {}
    out["ProductSKU"] = value["product_sku"]
    import capo_license_manager.types.checkout_type

    out["CheckoutType"] = (
        capo_license_manager.types.checkout_type._serialize_aws_json_1_1(
            value["checkout_type"]
        )
    )
    out["KeyFingerprint"] = value["key_fingerprint"]
    import capo_license_manager.types.entitlement_data_list

    out["Entitlements"] = (
        capo_license_manager.types.entitlement_data_list._serialize_aws_json_1_1(
            value["entitlements"]
        )
    )
    out["ClientToken"] = value["client_token"]
    if "beneficiary" in value:
        out["Beneficiary"] = value["beneficiary"]
    if "node_id" in value:
        out["NodeId"] = value["node_id"]
    return out
