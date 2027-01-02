"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ConfigureHealthCheckOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.health_check


class ConfigureHealthCheckOutput(TypedDict, closed=True):
    health_check: NotRequired[
        "capo_elastic_load_balancing.types.health_check.HealthCheck"
    ]
    """<p>The updated health check.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ConfigureHealthCheckOutput:
    out: ConfigureHealthCheckOutput = {}  # type: ignore[typeddict-item]
    child_health_check = el.find("HealthCheck")
    if child_health_check is not None:
        import capo_elastic_load_balancing.types.health_check

        out["health_check"] = (
            capo_elastic_load_balancing.types.health_check._deserialize_query(
                child_health_check
            )
        )
    return out
