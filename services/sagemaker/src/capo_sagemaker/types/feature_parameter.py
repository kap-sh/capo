"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_parameter_key
    import capo_sagemaker.types.feature_parameter_value


class FeatureParameter(TypedDict, closed=True):
    key: NotRequired["capo_sagemaker.types.feature_parameter_key.FeatureParameterKey"]
    """<p>A key that must contain a value to describe the feature.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.feature_parameter_value.FeatureParameterValue"
    ]
    """<p>The value that belongs to a key.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureParameter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> FeatureParameter:
    out: FeatureParameter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
