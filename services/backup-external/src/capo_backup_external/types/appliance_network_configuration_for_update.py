"""Generated from Smithy shape ``com.amazonaws.backupexternal#ApplianceNetworkConfigurationForUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.string_list


class ApplianceNetworkConfigurationForUpdate(TypedDict, closed=True):
    domain_name: NotRequired["str"]
    """The domain name for the appliance."""
    search_domains: NotRequired["capo_backup_external.types.string_list.StringList"]
    """The domain search list for the appliance."""
    dns_servers: NotRequired["capo_backup_external.types.string_list.StringList"]
    """The Domain Name System (DNS) servers for the appliance."""
    ntp_servers: NotRequired["capo_backup_external.types.string_list.StringList"]
    """The Network Time Protocol (NTP) servers for the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: ApplianceNetworkConfigurationForUpdate) -> dict:
    out: dict = {}
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "search_domains" in value:
        import capo_backup_external.types.string_list

        out["SearchDomains"] = capo_backup_external.types.string_list.serialize_json(
            value["search_domains"]
        )
    if "dns_servers" in value:
        import capo_backup_external.types.string_list

        out["DnsServers"] = capo_backup_external.types.string_list.serialize_json(
            value["dns_servers"]
        )
    if "ntp_servers" in value:
        import capo_backup_external.types.string_list

        out["NtpServers"] = capo_backup_external.types.string_list.serialize_json(
            value["ntp_servers"]
        )
    return out


def deserialize_json(data: dict) -> ApplianceNetworkConfigurationForUpdate:
    out: ApplianceNetworkConfigurationForUpdate = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("SearchDomains") is not None:
        import capo_backup_external.types.string_list

        out["search_domains"] = capo_backup_external.types.string_list.deserialize_json(
            data["SearchDomains"]
        )
    if data.get("DnsServers") is not None:
        import capo_backup_external.types.string_list

        out["dns_servers"] = capo_backup_external.types.string_list.deserialize_json(
            data["DnsServers"]
        )
    if data.get("NtpServers") is not None:
        import capo_backup_external.types.string_list

        out["ntp_servers"] = capo_backup_external.types.string_list.deserialize_json(
            data["NtpServers"]
        )
    return out
