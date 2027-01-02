"""Generated from Smithy shape ``com.amazonaws.odb#StsAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.managed_resource_status
    import capo_odb.types.string_list


class StsAccess(TypedDict, closed=True):
    status: NotRequired["capo_odb.types.managed_resource_status.ManagedResourceStatus"]
    """<p>The current status of the Amazon Web Services Security Token Service (STS) access configuration.</p>"""
    ipv4_addresses: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The IPv4 addresses allowed for Amazon Web Services Security Token Service (STS) access.</p>"""
    domain_name: NotRequired["str"]
    """<p>The domain name for Amazon Web Services Security Token Service (STS) access configuration.</p>"""
    sts_policy_document: NotRequired["str"]
    """<p>The Amazon Web Services Security Token Service (STS) policy document that defines permissions for token service usage.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StsAccess:
    out: StsAccess = {}  # type: ignore[typeddict-item]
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
    if data.get("stsPolicyDocument") is not None:
        out["sts_policy_document"] = data["stsPolicyDocument"]
    return out
