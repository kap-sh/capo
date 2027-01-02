"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#Route53HealthCheckList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.route53_health_check

Route53HealthCheckList: TypeAlias = list[
    "capo_arc_region_switch.types.route53_health_check.Route53HealthCheck"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Route53HealthCheckList:
    import capo_arc_region_switch.types.route53_health_check

    out: Route53HealthCheckList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.route53_health_check._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Route53HealthCheckList:
    import capo_arc_region_switch.types.route53_health_check

    out: Route53HealthCheckList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.route53_health_check._deserialize_cbor(item)
        )
    return out
