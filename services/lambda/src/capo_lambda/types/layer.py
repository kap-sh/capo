"""Generated from Smithy shape ``com.amazonaws.lambda#Layer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.arn
    import capo_lambda.types.layer_version_arn
    import capo_lambda.types.long


class Layer(TypedDict, closed=True):
    arn: NotRequired["capo_lambda.types.layer_version_arn.LayerVersionArn"]
    """<p>The Amazon Resource Name (ARN) of the function layer.</p>"""
    code_size: "capo_lambda.types.long.Long"
    """<p>The size of the layer archive in bytes.</p>"""
    signing_profile_version_arn: NotRequired["capo_lambda.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for a signing profile version.</p>"""
    signing_job_arn: NotRequired["capo_lambda.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of a signing job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Layer:
    out: Layer = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CodeSize") is not None:
        out["code_size"] = data["CodeSize"]
    else:
        out["code_size"] = 0
    if data.get("SigningProfileVersionArn") is not None:
        out["signing_profile_version_arn"] = data["SigningProfileVersionArn"]
    if data.get("SigningJobArn") is not None:
        out["signing_job_arn"] = data["SigningJobArn"]
    return out
