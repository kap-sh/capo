"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#ImportModelVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.model_version
    import capo_lookoutequipment.types.model_version_arn
    import capo_lookoutequipment.types.model_version_status


class ImportModelVersionResponse(TypedDict, closed=True):
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name for the machine learning model.</p>"""
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the model being created. </p>"""
    model_version_arn: NotRequired[
        "capo_lookoutequipment.types.model_version_arn.ModelVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model version being created. </p>"""
    model_version: NotRequired["capo_lookoutequipment.types.model_version.ModelVersion"]
    """<p>The version of the model being created.</p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.model_version_status.ModelVersionStatus"
    ]
    """<p>The status of the <code>ImportModelVersion</code> operation. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ImportModelVersionResponse:
    out: ImportModelVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("ModelVersionArn") is not None:
        out["model_version_arn"] = data["ModelVersionArn"]
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.model_version_status

        out["status"] = (
            capo_lookoutequipment.types.model_version_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
