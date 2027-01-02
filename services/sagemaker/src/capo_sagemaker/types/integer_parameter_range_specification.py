"""Generated from Smithy shape ``com.amazonaws.sagemaker#IntegerParameterRangeSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.parameter_value


class IntegerParameterRangeSpecification(TypedDict, closed=True):
    min_value: NotRequired["capo_sagemaker.types.parameter_value.ParameterValue"]
    """<p>The minimum integer value allowed.</p>"""
    max_value: NotRequired["capo_sagemaker.types.parameter_value.ParameterValue"]
    """<p>The maximum integer value allowed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegerParameterRangeSpecification) -> dict:
    out: dict = {}
    if "min_value" in value:
        out["MinValue"] = value["min_value"]
    if "max_value" in value:
        out["MaxValue"] = value["max_value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> IntegerParameterRangeSpecification:
    out: IntegerParameterRangeSpecification = {}  # type: ignore[typeddict-item]
    if data.get("MinValue") is not None:
        out["min_value"] = data["MinValue"]
    if data.get("MaxValue") is not None:
        out["max_value"] = data["MaxValue"]
    return out
