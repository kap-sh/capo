"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateLicenseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.client_token
    import capo_license_manager.types.consumption_configuration
    import capo_license_manager.types.datetime_range
    import capo_license_manager.types.entitlement_list
    import capo_license_manager.types.issuer
    import capo_license_manager.types.metadata_list
    import capo_license_manager.types.string
    import capo_license_manager.types.tag_list


class CreateLicenseRequest(TypedDict, closed=True):
    license_name: "capo_license_manager.types.string.String"
    """<p>License name.</p>"""
    product_name: "capo_license_manager.types.string.String"
    """<p>Product name.</p>"""
    product_sku: "capo_license_manager.types.string.String"
    """<p>Product SKU.</p>"""
    issuer: "capo_license_manager.types.issuer.Issuer"
    """<p>License issuer.</p>"""
    home_region: "capo_license_manager.types.string.String"
    """<p>Home Region for the license.</p>"""
    validity: "capo_license_manager.types.datetime_range.DatetimeRange"
    """<p>Date and time range during which the license is valid, in ISO8601-UTC format.</p>"""
    entitlements: "capo_license_manager.types.entitlement_list.EntitlementList"
    """<p>License entitlements.</p>"""
    beneficiary: "capo_license_manager.types.string.String"
    """<p>License beneficiary.</p>"""
    consumption_configuration: (
        "capo_license_manager.types.consumption_configuration.ConsumptionConfiguration"
    )
    """<p>Configuration for consumption of the license. Choose a provisional configuration for workloads running with continuous connectivity. Choose a borrow configuration for workloads with offline usage.</p>"""
    license_metadata: NotRequired[
        "capo_license_manager.types.metadata_list.MetadataList"
    ]
    """<p>Information about the license.</p>"""
    client_token: "capo_license_manager.types.client_token.ClientToken"
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    tags: NotRequired["capo_license_manager.types.tag_list.TagList"]
    """<p>Tags to add to the license. For more information about tagging support in License Manager, see the <a href="https://docs.aws.amazon.com/license-manager/latest/APIReference/API_TagResource.html">TagResource</a> operation.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateLicenseRequest) -> dict:
    out: dict = {}
    out["LicenseName"] = value["license_name"]
    out["ProductName"] = value["product_name"]
    out["ProductSKU"] = value["product_sku"]
    import capo_license_manager.types.issuer

    out["Issuer"] = capo_license_manager.types.issuer._serialize_aws_json_1_1(
        value["issuer"]
    )
    out["HomeRegion"] = value["home_region"]
    import capo_license_manager.types.datetime_range

    out["Validity"] = capo_license_manager.types.datetime_range._serialize_aws_json_1_1(
        value["validity"]
    )
    import capo_license_manager.types.entitlement_list

    out["Entitlements"] = (
        capo_license_manager.types.entitlement_list._serialize_aws_json_1_1(
            value["entitlements"]
        )
    )
    out["Beneficiary"] = value["beneficiary"]
    import capo_license_manager.types.consumption_configuration

    out["ConsumptionConfiguration"] = (
        capo_license_manager.types.consumption_configuration._serialize_aws_json_1_1(
            value["consumption_configuration"]
        )
    )
    if "license_metadata" in value:
        import capo_license_manager.types.metadata_list

        out["LicenseMetadata"] = (
            capo_license_manager.types.metadata_list._serialize_aws_json_1_1(
                value["license_metadata"]
            )
        )
    out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_license_manager.types.tag_list

        out["Tags"] = capo_license_manager.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
