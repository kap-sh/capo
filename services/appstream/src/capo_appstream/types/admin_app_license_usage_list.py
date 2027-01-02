"""Generated from Smithy shape ``com.amazonaws.appstream#AdminAppLicenseUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.admin_app_license_usage_record

AdminAppLicenseUsageList: TypeAlias = list[
    "capo_appstream.types.admin_app_license_usage_record.AdminAppLicenseUsageRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AdminAppLicenseUsageList:
    import capo_appstream.types.admin_app_license_usage_record

    out: AdminAppLicenseUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.admin_app_license_usage_record._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AdminAppLicenseUsageList:
    import capo_appstream.types.admin_app_license_usage_record

    out: AdminAppLicenseUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.admin_app_license_usage_record._deserialize_cbor(item)
        )
    return out
