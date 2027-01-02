"""Generated from Smithy shape ``com.amazonaws.route53resolver#ResolverConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.account_id
    import capo_route53resolver.types.resolver_autodefined_reverse_status
    import capo_route53resolver.types.resource_id


class ResolverConfig(TypedDict, closed=True):
    id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>ID for the Resolver configuration.</p>"""
    resource_id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the Amazon Virtual Private Cloud VPC or a Route 53 Profile that you're configuring Resolver for.</p>"""
    owner_id: NotRequired["capo_route53resolver.types.account_id.AccountId"]
    """<p>The owner account ID of the Amazon Virtual Private Cloud VPC.</p>"""
    autodefined_reverse: NotRequired[
        "capo_route53resolver.types.resolver_autodefined_reverse_status.ResolverAutodefinedReverseStatus"
    ]
    """<p> The status of whether or not the Resolver will create autodefined rules for reverse DNS lookups. This is enabled by default. The status can be one of following:</p> <ul> <li> <p> <b>ENABLING:</b> Autodefined rules for reverse DNS lookups are being enabled but are not complete.</p> </li> <li> <p> <b>ENABLED:</b> Autodefined rules for reverse DNS lookups are enabled.</p> </li> <li> <p> <b>DISABLING:</b> Autodefined rules for reverse DNS lookups are being disabled but are not complete.</p> </li> <li> <p> <b>DISABLED:</b> Autodefined rules for reverse DNS lookups are disabled.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolverConfig:
    out: ResolverConfig = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("AutodefinedReverse") is not None:
        import capo_route53resolver.types.resolver_autodefined_reverse_status

        out["autodefined_reverse"] = (
            capo_route53resolver.types.resolver_autodefined_reverse_status._deserialize_aws_json_1_1(
                data["AutodefinedReverse"]
            )
        )
    return out
