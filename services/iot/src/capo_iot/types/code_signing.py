"""Generated from Smithy shape ``com.amazonaws.iot#CodeSigning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.custom_code_signing
    import capo_iot.types.signing_job_id
    import capo_iot.types.start_signing_job_parameter


class CodeSigning(TypedDict, closed=True):
    aws_signer_job_id: NotRequired["capo_iot.types.signing_job_id.SigningJobId"]
    """<p>The ID of the <code>AWSSignerJob</code> which was created to sign the file.</p>"""
    start_signing_job_parameter: NotRequired[
        "capo_iot.types.start_signing_job_parameter.StartSigningJobParameter"
    ]
    """<p>Describes the code-signing job.</p>"""
    custom_code_signing: NotRequired[
        "capo_iot.types.custom_code_signing.CustomCodeSigning"
    ]
    """<p>A custom method for code signing a file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeSigning) -> dict:
    out: dict = {}
    if "aws_signer_job_id" in value:
        out["awsSignerJobId"] = value["aws_signer_job_id"]
    if "start_signing_job_parameter" in value:
        import capo_iot.types.start_signing_job_parameter

        out["startSigningJobParameter"] = (
            capo_iot.types.start_signing_job_parameter._serialize_json(
                value["start_signing_job_parameter"]
            )
        )
    if "custom_code_signing" in value:
        import capo_iot.types.custom_code_signing

        out["customCodeSigning"] = capo_iot.types.custom_code_signing._serialize_json(
            value["custom_code_signing"]
        )
    return out


def _deserialize_json(data: dict) -> CodeSigning:
    out: CodeSigning = {}  # type: ignore[typeddict-item]
    if data.get("awsSignerJobId") is not None:
        out["aws_signer_job_id"] = data["awsSignerJobId"]
    if data.get("startSigningJobParameter") is not None:
        import capo_iot.types.start_signing_job_parameter

        out["start_signing_job_parameter"] = (
            capo_iot.types.start_signing_job_parameter._deserialize_json(
                data["startSigningJobParameter"]
            )
        )
    if data.get("customCodeSigning") is not None:
        import capo_iot.types.custom_code_signing

        out["custom_code_signing"] = (
            capo_iot.types.custom_code_signing._deserialize_json(
                data["customCodeSigning"]
            )
        )
    return out
