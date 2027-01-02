"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_config

FirewallConfigList: TypeAlias = list[
    "capo_route53resolver.types.firewall_config.FirewallConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallConfigList:
    import capo_route53resolver.types.firewall_config

    out: FirewallConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_config._deserialize_aws_json_1_1(item)
        )
    return out
