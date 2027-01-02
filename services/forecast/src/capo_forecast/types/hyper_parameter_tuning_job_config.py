"""Generated from Smithy shape ``com.amazonaws.forecast#HyperParameterTuningJobConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.parameter_ranges


class HyperParameterTuningJobConfig(TypedDict, closed=True):
    parameter_ranges: NotRequired[
        "capo_forecast.types.parameter_ranges.ParameterRanges"
    ]
    """<p>Specifies the ranges of valid values for the hyperparameters.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterTuningJobConfig) -> dict:
    out: dict = {}
    if "parameter_ranges" in value:
        import capo_forecast.types.parameter_ranges

        out["ParameterRanges"] = (
            capo_forecast.types.parameter_ranges._serialize_aws_json_1_1(
                value["parameter_ranges"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HyperParameterTuningJobConfig:
    out: HyperParameterTuningJobConfig = {}  # type: ignore[typeddict-item]
    if data.get("ParameterRanges") is not None:
        import capo_forecast.types.parameter_ranges

        out["parameter_ranges"] = (
            capo_forecast.types.parameter_ranges._deserialize_aws_json_1_1(
                data["ParameterRanges"]
            )
        )
    return out
