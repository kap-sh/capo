"""Generated from Smithy shape ``com.amazonaws.lightsail#CreateDomainEntryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.domain_entry
    import capo_lightsail.types.domain_name


class CreateDomainEntryRequest(TypedDict, closed=True):
    domain_name: "capo_lightsail.types.domain_name.DomainName"
    """<p>The domain name (<code>example.com</code>) for which you want to create the domain entry.</p>"""
    domain_entry: "capo_lightsail.types.domain_entry.DomainEntry"
    """<p>An array of key-value pairs containing information about the domain entry request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateDomainEntryRequest) -> dict:
    out: dict = {}
    out["domainName"] = value["domain_name"]
    import capo_lightsail.types.domain_entry

    out["domainEntry"] = capo_lightsail.types.domain_entry._serialize_aws_json_1_1(
        value["domain_entry"]
    )
    return out
