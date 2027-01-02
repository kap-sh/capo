"""Generated from Smithy shape ``com.amazonaws.route53resolver#ImportFirewallDomainsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.domain_list_file_url
    import capo_route53resolver.types.firewall_domain_import_operation
    import capo_route53resolver.types.resource_id


class ImportFirewallDomainsRequest(TypedDict, closed=True):
    firewall_domain_list_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the domain list that you want to modify with the import operation.</p>"""
    operation: "capo_route53resolver.types.firewall_domain_import_operation.FirewallDomainImportOperation"
    """<p>What you want DNS Firewall to do with the domains that are listed in the file. This must be set to <code>REPLACE</code>, which updates the domain list to exactly match the list in the file. </p>"""
    domain_file_url: "capo_route53resolver.types.domain_list_file_url.DomainListFileUrl"
    """<p>The fully qualified URL or URI of the file stored in Amazon Simple Storage Service (Amazon S3) that contains the list of domains to import.</p> <p>The file must be in an S3 bucket that's in the same Region as your DNS Firewall. The file must be a text file and must contain a single domain per line.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportFirewallDomainsRequest) -> dict:
    out: dict = {}
    out["FirewallDomainListId"] = value["firewall_domain_list_id"]
    import capo_route53resolver.types.firewall_domain_import_operation

    out["Operation"] = (
        capo_route53resolver.types.firewall_domain_import_operation._serialize_aws_json_1_1(
            value["operation"]
        )
    )
    out["DomainFileUrl"] = value["domain_file_url"]
    return out
