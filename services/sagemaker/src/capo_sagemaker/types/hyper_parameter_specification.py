"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.boolean
    import capo_sagemaker.types.entity_description
    import capo_sagemaker.types.hyper_parameter_value
    import capo_sagemaker.types.parameter_name
    import capo_sagemaker.types.parameter_range
    import capo_sagemaker.types.parameter_type


class HyperParameterSpecification(TypedDict, closed=True):
    name: NotRequired["capo_sagemaker.types.parameter_name.ParameterName"]
    """<p>The name of this hyperparameter. The name must be unique.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.entity_description.EntityDescription"
    ]
    """<p>A brief description of the hyperparameter.</p>"""
    type: NotRequired["capo_sagemaker.types.parameter_type.ParameterType"]
    """<p>The type of this hyperparameter. The valid types are <code>Integer</code>, <code>Continuous</code>, <code>Categorical</code>, and <code>FreeText</code>.</p>"""
    range: NotRequired["capo_sagemaker.types.parameter_range.ParameterRange"]
    """<p>The allowed range for this hyperparameter.</p>"""
    is_tunable: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Indicates whether this hyperparameter is tunable in a hyperparameter tuning job.</p>"""
    is_required: NotRequired["capo_sagemaker.types.boolean.Boolean"]
    """<p>Indicates whether this hyperparameter is required.</p>"""
    default_value: NotRequired[
        "capo_sagemaker.types.hyper_parameter_value.HyperParameterValue"
    ]
    """<p>The default value for this hyperparameter. If a default value is specified, a hyperparameter cannot be required.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterSpecification) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "type" in value:
        import capo_sagemaker.types.parameter_type

        out["Type"] = capo_sagemaker.types.parameter_type._serialize_aws_json_1_1(
            value["type"]
        )
    if "range" in value:
        import capo_sagemaker.types.parameter_range

        out["Range"] = capo_sagemaker.types.parameter_range._serialize_aws_json_1_1(
            value["range"]
        )
    if "is_tunable" in value:
        out["IsTunable"] = value["is_tunable"]
    if "is_required" in value:
        out["IsRequired"] = value["is_required"]
    if "default_value" in value:
        out["DefaultValue"] = value["default_value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> HyperParameterSpecification:
    out: HyperParameterSpecification = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Type") is not None:
        import capo_sagemaker.types.parameter_type

        out["type"] = capo_sagemaker.types.parameter_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("Range") is not None:
        import capo_sagemaker.types.parameter_range

        out["range"] = capo_sagemaker.types.parameter_range._deserialize_aws_json_1_1(
            data["Range"]
        )
    if data.get("IsTunable") is not None:
        out["is_tunable"] = data["IsTunable"]
    if data.get("IsRequired") is not None:
        out["is_required"] = data["IsRequired"]
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    return out
