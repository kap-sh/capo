"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceNetworkConfigurationForCreate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.string_list


class ApplianceNetworkConfigurationForCreate(TypedDict, closed=True):
    subnet_gateway: "str"
    """The subnet gateway for the appliance."""
    subnet_mask: "str"
    """The subnet mask for the appliance."""
    dns_servers: "capo_backup_external.types.string_list.StringList"
    """The Domain Name System (DNS) servers for the appliance."""
    ntp_servers: "capo_backup_external.types.string_list.StringList"
    """The Network Time Protocol (NTP) servers for the appliance."""
    domain_name: NotRequired["str"]
    """The domain name for the appliance."""
    search_domains: NotRequired["capo_backup_external.types.string_list.StringList"]
    """The domain search list for the appliance."""


# --- restJson1 ser/de ---
def _serialize_json(value: ApplianceNetworkConfigurationForCreate) -> dict:
    out: dict = {}
    out["SubnetGateway"] = value["subnet_gateway"]
    out["SubnetMask"] = value["subnet_mask"]
    import capo_backup_external.types.string_list

    out["DnsServers"] = capo_backup_external.types.string_list._serialize_json(
        value["dns_servers"]
    )
    import capo_backup_external.types.string_list

    out["NtpServers"] = capo_backup_external.types.string_list._serialize_json(
        value["ntp_servers"]
    )
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "search_domains" in value:
        import capo_backup_external.types.string_list

        out["SearchDomains"] = capo_backup_external.types.string_list._serialize_json(
            value["search_domains"]
        )
    return out
