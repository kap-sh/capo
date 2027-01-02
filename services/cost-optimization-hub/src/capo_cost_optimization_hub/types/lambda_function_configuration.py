"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#LambdaFunctionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.compute_configuration


class LambdaFunctionConfiguration(TypedDict, closed=True):
    compute: NotRequired[
        "capo_cost_optimization_hub.types.compute_configuration.ComputeConfiguration"
    ]
    """<p>Details about the compute configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> LambdaFunctionConfiguration:
    out: LambdaFunctionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("compute") is not None:
        import capo_cost_optimization_hub.types.compute_configuration

        out["compute"] = (
            capo_cost_optimization_hub.types.compute_configuration._deserialize_aws_json_1_0(
                data["compute"]
            )
        )
    return out
