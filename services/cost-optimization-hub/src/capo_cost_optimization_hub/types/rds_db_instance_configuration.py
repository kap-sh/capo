"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#RdsDbInstanceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.db_instance_configuration


class RdsDbInstanceConfiguration(TypedDict, closed=True):
    instance: NotRequired[
        "capo_cost_optimization_hub.types.db_instance_configuration.DbInstanceConfiguration"
    ]
    """<p>Details about the instance configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RdsDbInstanceConfiguration:
    out: RdsDbInstanceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_cost_optimization_hub.types.db_instance_configuration

        out["instance"] = (
            capo_cost_optimization_hub.types.db_instance_configuration._deserialize_aws_json_1_0(
                data["instance"]
            )
        )
    return out
