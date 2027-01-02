"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.domain_name


class GetDomainRequest(TypedDict, closed=True):
    domain_name: "capo_lightsail.types.domain_name.DomainName"
    """<p>The domain name for which your want to return information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDomainRequest) -> dict:
    out: dict = {}
    out["domainName"] = value["domain_name"]
    return out
