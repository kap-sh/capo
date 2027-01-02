"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.entitlement_usage_list


class LicenseUsage(TypedDict, closed=True):
    entitlement_usages: NotRequired[
        "capo_license_manager.types.entitlement_usage_list.EntitlementUsageList"
    ]
    """<p>License entitlement usages.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LicenseUsage:
    out: LicenseUsage = {}  # type: ignore[typeddict-item]
    if data.get("EntitlementUsages") is not None:
        import capo_license_manager.types.entitlement_usage_list

        out["entitlement_usages"] = (
            capo_license_manager.types.entitlement_usage_list._deserialize_aws_json_1_1(
                data["EntitlementUsages"]
            )
        )
    return out
