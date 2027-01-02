"""Generated from Smithy shape ``com.amazonaws.licensemanager#ConsumedLicenseSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.box_long
    import capo_license_manager.types.resource_type


class ConsumedLicenseSummary(TypedDict, closed=True):
    resource_type: NotRequired["capo_license_manager.types.resource_type.ResourceType"]
    """<p>Resource type of the resource consuming a license.</p>"""
    consumed_licenses: NotRequired["capo_license_manager.types.box_long.BoxLong"]
    """<p>Number of licenses consumed by the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConsumedLicenseSummary:
    out: ConsumedLicenseSummary = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        import capo_license_manager.types.resource_type

        out["resource_type"] = (
            capo_license_manager.types.resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("ConsumedLicenses") is not None:
        out["consumed_licenses"] = data["ConsumedLicenses"]
    return out
