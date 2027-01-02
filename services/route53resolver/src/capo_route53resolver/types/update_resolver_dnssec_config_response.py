"""Generated from Smithy shape ``com.amazonaws.route53resolver#UpdateResolverDnssecConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resolver_dnssec_config


class UpdateResolverDnssecConfigResponse(TypedDict, closed=True):
    resolver_dnssec_config: NotRequired[
        "capo_route53resolver.types.resolver_dnssec_config.ResolverDnssecConfig"
    ]
    """<p>A complex type that contains settings for the specified DNSSEC configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateResolverDnssecConfigResponse:
    out: UpdateResolverDnssecConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResolverDNSSECConfig") is not None:
        import capo_route53resolver.types.resolver_dnssec_config

        out["resolver_dnssec_config"] = (
            capo_route53resolver.types.resolver_dnssec_config._deserialize_aws_json_1_1(
                data["ResolverDNSSECConfig"]
            )
        )
    return out
