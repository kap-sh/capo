"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ConfigureHealthCheckInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.health_check


class ConfigureHealthCheckInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    health_check: "capo_elastic_load_balancing.types.health_check.HealthCheck"
    """<p>The configuration information.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ConfigureHealthCheckInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    import capo_elastic_load_balancing.types.health_check

    capo_elastic_load_balancing.types.health_check._serialize_query(
        value["health_check"], pairs, f"{key_prefix}HealthCheck"
    )
