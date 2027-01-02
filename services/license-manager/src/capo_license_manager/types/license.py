"""Generated from Smithy shape ``com.amazonaws.licensemanager#License``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.arn
    import capo_license_manager.types.consumption_configuration
    import capo_license_manager.types.datetime_range
    import capo_license_manager.types.entitlement_list
    import capo_license_manager.types.iso8601_date_time
    import capo_license_manager.types.issuer_details
    import capo_license_manager.types.license_status
    import capo_license_manager.types.metadata_list
    import capo_license_manager.types.string


class License(TypedDict, closed=True):
    license_arn: NotRequired["capo_license_manager.types.arn.Arn"]
    """<p>Amazon Resource Name (ARN) of the license.</p>"""
    license_name: NotRequired["capo_license_manager.types.string.String"]
    """<p>License name.</p>"""
    product_name: NotRequired["capo_license_manager.types.string.String"]
    """<p>Product name.</p>"""
    product_sku: NotRequired["capo_license_manager.types.string.String"]
    """<p>Product SKU.</p>"""
    issuer: NotRequired["capo_license_manager.types.issuer_details.IssuerDetails"]
    """<p>License issuer.</p>"""
    home_region: NotRequired["capo_license_manager.types.string.String"]
    """<p>Home Region of the license.</p>"""
    status: NotRequired["capo_license_manager.types.license_status.LicenseStatus"]
    """<p>License status.</p>"""
    validity: NotRequired["capo_license_manager.types.datetime_range.DatetimeRange"]
    """<p>Date and time range during which the license is valid, in ISO8601-UTC format.</p>"""
    beneficiary: NotRequired["capo_license_manager.types.string.String"]
    """<p>License beneficiary.</p>"""
    entitlements: NotRequired[
        "capo_license_manager.types.entitlement_list.EntitlementList"
    ]
    """<p>License entitlements.</p>"""
    consumption_configuration: NotRequired[
        "capo_license_manager.types.consumption_configuration.ConsumptionConfiguration"
    ]
    """<p>Configuration for consumption of the license.</p>"""
    license_metadata: NotRequired[
        "capo_license_manager.types.metadata_list.MetadataList"
    ]
    """<p>License metadata.</p>"""
    create_time: NotRequired[
        "capo_license_manager.types.iso8601_date_time.ISO8601DateTime"
    ]
    """<p>License creation time.</p>"""
    version: NotRequired["capo_license_manager.types.string.String"]
    """<p>License version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> License:
    out: License = {}  # type: ignore[typeddict-item]
    if data.get("LicenseArn") is not None:
        out["license_arn"] = data["LicenseArn"]
    if data.get("LicenseName") is not None:
        out["license_name"] = data["LicenseName"]
    if data.get("ProductName") is not None:
        out["product_name"] = data["ProductName"]
    if data.get("ProductSKU") is not None:
        out["product_sku"] = data["ProductSKU"]
    if data.get("Issuer") is not None:
        import capo_license_manager.types.issuer_details

        out["issuer"] = (
            capo_license_manager.types.issuer_details._deserialize_aws_json_1_1(
                data["Issuer"]
            )
        )
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    if data.get("Status") is not None:
        import capo_license_manager.types.license_status

        out["status"] = (
            capo_license_manager.types.license_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Validity") is not None:
        import capo_license_manager.types.datetime_range

        out["validity"] = (
            capo_license_manager.types.datetime_range._deserialize_aws_json_1_1(
                data["Validity"]
            )
        )
    if data.get("Beneficiary") is not None:
        out["beneficiary"] = data["Beneficiary"]
    if data.get("Entitlements") is not None:
        import capo_license_manager.types.entitlement_list

        out["entitlements"] = (
            capo_license_manager.types.entitlement_list._deserialize_aws_json_1_1(
                data["Entitlements"]
            )
        )
    if data.get("ConsumptionConfiguration") is not None:
        import capo_license_manager.types.consumption_configuration

        out["consumption_configuration"] = (
            capo_license_manager.types.consumption_configuration._deserialize_aws_json_1_1(
                data["ConsumptionConfiguration"]
            )
        )
    if data.get("LicenseMetadata") is not None:
        import capo_license_manager.types.metadata_list

        out["license_metadata"] = (
            capo_license_manager.types.metadata_list._deserialize_aws_json_1_1(
                data["LicenseMetadata"]
            )
        )
    if data.get("CreateTime") is not None:
        out["create_time"] = data["CreateTime"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
