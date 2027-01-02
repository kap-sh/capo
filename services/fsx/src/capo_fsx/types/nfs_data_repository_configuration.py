"""Generated from Smithy shape ``com.amazonaws.fsx#NFSDataRepositoryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.auto_export_policy
    import capo_fsx.types.nfs_version
    import capo_fsx.types.repository_dns_ips


class NFSDataRepositoryConfiguration(TypedDict, closed=True):
    version: NotRequired["capo_fsx.types.nfs_version.NfsVersion"]
    """<p>The version of the NFS (Network File System) protocol of the NFS data repository. Currently, the only supported value is <code>NFS3</code>, which indicates that the data repository must support the NFSv3 protocol.</p>"""
    dns_ips: NotRequired["capo_fsx.types.repository_dns_ips.RepositoryDnsIps"]
    """<p>A list of up to 2 IP addresses of DNS servers used to resolve the NFS file system domain name. The provided IP addresses can either be the IP addresses of a DNS forwarder or resolver that the customer manages and runs inside the customer VPC, or the IP addresses of the on-premises DNS servers.</p>"""
    auto_export_policy: NotRequired[
        "capo_fsx.types.auto_export_policy.AutoExportPolicy"
    ]
    """<p>This parameter is not supported for Amazon File Cache.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> NFSDataRepositoryConfiguration:
    out: NFSDataRepositoryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        import capo_fsx.types.nfs_version

        out["version"] = capo_fsx.types.nfs_version._deserialize_aws_json_1_1(
            data["Version"]
        )
    if data.get("DnsIps") is not None:
        import capo_fsx.types.repository_dns_ips

        out["dns_ips"] = capo_fsx.types.repository_dns_ips._deserialize_aws_json_1_1(
            data["DnsIps"]
        )
    if data.get("AutoExportPolicy") is not None:
        import capo_fsx.types.auto_export_policy

        out["auto_export_policy"] = (
            capo_fsx.types.auto_export_policy._deserialize_aws_json_1_1(
                data["AutoExportPolicy"]
            )
        )
    return out
