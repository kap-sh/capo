"""Generated from Smithy shape ``com.amazonaws.odb#CrossRegionS3RestoreSourcesAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.managed_resource_status
    import capo_odb.types.string_list


class CrossRegionS3RestoreSourcesAccess(TypedDict, closed=True):
    region: NotRequired["str"]
    """<p>The Amazon Web Services Region for cross-Region Amazon S3 restore access.</p>"""
    ipv4_addresses: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The IPv4 addresses allowed for cross-Region Amazon S3 restore access.</p>"""
    status: NotRequired["capo_odb.types.managed_resource_status.ManagedResourceStatus"]
    """<p>The current status of the cross-Region Amazon S3 restore access configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CrossRegionS3RestoreSourcesAccess:
    out: CrossRegionS3RestoreSourcesAccess = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("ipv4Addresses") is not None:
        import capo_odb.types.string_list

        out["ipv4_addresses"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["ipv4Addresses"]
        )
    if data.get("status") is not None:
        import capo_odb.types.managed_resource_status

        out["status"] = (
            capo_odb.types.managed_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    return out
