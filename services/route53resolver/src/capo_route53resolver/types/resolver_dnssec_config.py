"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverDnssecConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.account_id
    import capo_route53resolver.types.resolver_dnssec_validation_status
    import capo_route53resolver.types.resource_id


class ResolverDnssecConfig(TypedDict, closed=True):
    id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID for a configuration for DNSSEC validation.</p>"""
    owner_id: NotRequired["capo_route53resolver.types.account_id.AccountId"]
    """<p>The owner account ID of the virtual private cloud (VPC) for a configuration for DNSSEC validation.</p>"""
    resource_id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the virtual private cloud (VPC) that you're configuring the DNSSEC validation status for.</p>"""
    validation_status: NotRequired[
        "capo_route53resolver.types.resolver_dnssec_validation_status.ResolverDNSSECValidationStatus"
    ]
    """<p>The validation status for a DNSSEC configuration. The status can be one of the following:</p> <ul> <li> <p> <b>ENABLING:</b> DNSSEC validation is being enabled but is not complete.</p> </li> <li> <p> <b>ENABLED:</b> DNSSEC validation is enabled.</p> </li> <li> <p> <b>DISABLING:</b> DNSSEC validation is being disabled but is not complete.</p> </li> <li> <p> <b>DISABLED</b> DNSSEC validation is disabled.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolverDnssecConfig:
    out: ResolverDnssecConfig = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ValidationStatus") is not None:
        import capo_route53resolver.types.resolver_dnssec_validation_status

        out["validation_status"] = (
            capo_route53resolver.types.resolver_dnssec_validation_status._deserialize_aws_json_1_1(
                data["ValidationStatus"]
            )
        )
    return out
