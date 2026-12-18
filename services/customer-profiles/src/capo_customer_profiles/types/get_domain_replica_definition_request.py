"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetDomainReplicaDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.aws_region
    import capo_customer_profiles.types.name


class GetDomainReplicaDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    region: "capo_customer_profiles.types.aws_region.awsRegion"
    """<p>The replica Region of the definition to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDomainReplicaDefinitionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDomainReplicaDefinitionRequest:
    out: GetDomainReplicaDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    else:
        out["region"] = ""
    return out
