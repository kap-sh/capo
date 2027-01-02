"""Generated from Smithy shape ``com.amazonaws.ssoadmin#RegionMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.date
    import capo_sso_admin.types.is_primary_region
    import capo_sso_admin.types.region_name
    import capo_sso_admin.types.region_status


class RegionMetadata(TypedDict, closed=True):
    region_name: NotRequired["capo_sso_admin.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region name.</p>"""
    status: NotRequired["capo_sso_admin.types.region_status.RegionStatus"]
    """<p>The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region extension workflow is in progress), or REMOVING (Region removal workflow is in progress).</p>"""
    added_date: NotRequired["capo_sso_admin.types.date.Date"]
    """<p>The timestamp when the Region was added to the IAM Identity Center instance. For the primary Region, this is the instance creation time.</p>"""
    is_primary_region: "capo_sso_admin.types.is_primary_region.IsPrimaryRegion"
    """<p>Indicates whether this is the primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegionMetadata:
    out: RegionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("Status") is not None:
        import capo_sso_admin.types.region_status

        out["status"] = capo_sso_admin.types.region_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("AddedDate") is not None:
        import capo_sso_admin.types.date

        out["added_date"] = capo_sso_admin.types.date._deserialize_aws_json_1_1(
            data["AddedDate"]
        )
    if data.get("IsPrimaryRegion") is not None:
        out["is_primary_region"] = data["IsPrimaryRegion"]
    else:
        out["is_primary_region"] = False
    return out
