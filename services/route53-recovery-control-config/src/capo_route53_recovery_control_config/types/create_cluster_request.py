"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#CreateClusterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s
    import capo_route53_recovery_control_config.types.__string_min1_max64_pattern_s
    import capo_route53_recovery_control_config.types.network_type


class CreateClusterRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max64_pattern_s.__stringMin1Max64PatternS"
    ]
    """<p>A unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request with an action, specify a client token in the request.</p>"""
    cluster_name: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max64_pattern_s.__stringMin1Max64PatternS"
    ]
    """<p>The name of the cluster.</p>"""
    tags: NotRequired[
        "capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s.__mapOf__stringMin0Max256PatternS"
    ]
    """<p>The tags associated with the cluster.</p>"""
    network_type: NotRequired[
        "capo_route53_recovery_control_config.types.network_type.NetworkType"
    ]
    """<p>The network type of the cluster. NetworkType can be one of the following: IPV4, DUALSTACK.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateClusterRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "cluster_name" in value:
        out["ClusterName"] = value["cluster_name"]
    if "tags" in value:
        import capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s

        out["Tags"] = (
            capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s._serialize_json(
                value["tags"]
            )
        )
    if "network_type" in value:
        import capo_route53_recovery_control_config.types.network_type

        out["NetworkType"] = (
            capo_route53_recovery_control_config.types.network_type._serialize_json(
                value["network_type"]
            )
        )
    return out
