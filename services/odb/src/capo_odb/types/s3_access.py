"""Generated from Smithy shape ``com.amazonaws.odb#S3Access``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.managed_resource_status
    import capo_odb.types.string_list


class S3Access(TypedDict, closed=True):
    status: NotRequired["capo_odb.types.managed_resource_status.ManagedResourceStatus"]
    """<p>The status of the Amazon S3 access.</p>"""
    ipv4_addresses: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The IPv4 addresses for the Amazon S3 access.</p>"""
    domain_name: NotRequired["str"]
    """<p>The domain name for the Amazon S3 access.</p>"""
    s3_policy_document: NotRequired["str"]
    """<p>The endpoint policy for the Amazon S3 access.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> S3Access:
    out: S3Access = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_odb.types.managed_resource_status

        out["status"] = (
            capo_odb.types.managed_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("ipv4Addresses") is not None:
        import capo_odb.types.string_list

        out["ipv4_addresses"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["ipv4Addresses"]
        )
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("s3PolicyDocument") is not None:
        out["s3_policy_document"] = data["s3PolicyDocument"]
    return out
