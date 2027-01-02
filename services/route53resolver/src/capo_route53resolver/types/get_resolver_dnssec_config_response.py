"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetResolverDnssecConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_dnssec_config


class GetResolverDnssecConfigResponse(TypedDict, closed=True):
    resolver_dnssec_config: NotRequired[
        "capo_route53resolver.types.resolver_dnssec_config.ResolverDnssecConfig"
    ]
    """<p>The information about a configuration for DNSSEC validation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResolverDnssecConfigResponse:
    out: GetResolverDnssecConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverDNSSECConfig") is not None:
        import capo_route53resolver.types.resolver_dnssec_config

        out["resolver_dnssec_config"] = (
            capo_route53resolver.types.resolver_dnssec_config._deserialize_aws_json_1_1(
                data["ResolverDNSSECConfig"]
            )
        )
    return out
