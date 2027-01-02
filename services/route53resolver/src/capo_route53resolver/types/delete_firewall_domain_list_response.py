"""Generated from Smithy shape ``com.amazonaws.route53resolver#DeleteFirewallDomainListResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_list


class DeleteFirewallDomainListResponse(TypedDict, closed=True):
    firewall_domain_list: NotRequired[
        "capo_route53resolver.types.firewall_domain_list.FirewallDomainList"
    ]
    """<p>The domain list that you just deleted. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteFirewallDomainListResponse:
    out: DeleteFirewallDomainListResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallDomainList") is not None:
        import capo_route53resolver.types.firewall_domain_list

        out["firewall_domain_list"] = (
            capo_route53resolver.types.firewall_domain_list._deserialize_aws_json_1_1(
                data["FirewallDomainList"]
            )
        )
    return out
