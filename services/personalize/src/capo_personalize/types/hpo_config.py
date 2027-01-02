"""Generated from Smithy shape ``com.amazonaws.personalize#HPOConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.hpo_objective
    import capo_personalize.types.hpo_resource_config
    import capo_personalize.types.hyper_parameter_ranges


class HPOConfig(TypedDict, closed=True):
    hpo_objective: NotRequired["capo_personalize.types.hpo_objective.HPOObjective"]
    """<p>The metric to optimize during HPO.</p> <note> <p>Amazon Personalize doesn't support configuring the <code>hpoObjective</code> at this time.</p> </note>"""
    hpo_resource_config: NotRequired[
        "capo_personalize.types.hpo_resource_config.HPOResourceConfig"
    ]
    """<p>Describes the resource configuration for HPO.</p>"""
    algorithm_hyper_parameter_ranges: NotRequired[
        "capo_personalize.types.hyper_parameter_ranges.HyperParameterRanges"
    ]
    """<p>The hyperparameters and their allowable ranges.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HPOConfig) -> dict:
    out: dict = {}
    if "hpo_objective" in value:
        import capo_personalize.types.hpo_objective

        out["hpoObjective"] = (
            capo_personalize.types.hpo_objective._serialize_aws_json_1_1(
                value["hpo_objective"]
            )
        )
    if "hpo_resource_config" in value:
        import capo_personalize.types.hpo_resource_config

        out["hpoResourceConfig"] = (
            capo_personalize.types.hpo_resource_config._serialize_aws_json_1_1(
                value["hpo_resource_config"]
            )
        )
    if "algorithm_hyper_parameter_ranges" in value:
        import capo_personalize.types.hyper_parameter_ranges

        out["algorithmHyperParameterRanges"] = (
            capo_personalize.types.hyper_parameter_ranges._serialize_aws_json_1_1(
                value["algorithm_hyper_parameter_ranges"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HPOConfig:
    out: HPOConfig = {}  # type: ignore[typeddict-item]
    if data.get("hpoObjective") is not None:
        import capo_personalize.types.hpo_objective

        out["hpo_objective"] = (
            capo_personalize.types.hpo_objective._deserialize_aws_json_1_1(
                data["hpoObjective"]
            )
        )
    if data.get("hpoResourceConfig") is not None:
        import capo_personalize.types.hpo_resource_config

        out["hpo_resource_config"] = (
            capo_personalize.types.hpo_resource_config._deserialize_aws_json_1_1(
                data["hpoResourceConfig"]
            )
        )
    if data.get("algorithmHyperParameterRanges") is not None:
        import capo_personalize.types.hyper_parameter_ranges

        out["algorithm_hyper_parameter_ranges"] = (
            capo_personalize.types.hyper_parameter_ranges._deserialize_aws_json_1_1(
                data["algorithmHyperParameterRanges"]
            )
        )
    return out
