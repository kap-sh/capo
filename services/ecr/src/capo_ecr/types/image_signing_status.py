"""Generated from Smithy shape ``com.amazonaws.ecr#ImageSigningStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.signing_profile_arn
    import capo_ecr.types.signing_status
    import capo_ecr.types.signing_status_failure_code
    import capo_ecr.types.signing_status_failure_reason


class ImageSigningStatus(TypedDict, closed=True):
    signing_profile_arn: NotRequired[
        "capo_ecr.types.signing_profile_arn.SigningProfileArn"
    ]
    """<p>The ARN of the Amazon Web Services Signer signing profile used to sign the image.</p>"""
    failure_code: NotRequired[
        "capo_ecr.types.signing_status_failure_code.SigningStatusFailureCode"
    ]
    """<p>The failure code, which is only present if <code>status</code> is <code>FAILED</code>.</p>"""
    failure_reason: NotRequired[
        "capo_ecr.types.signing_status_failure_reason.SigningStatusFailureReason"
    ]
    """<p>A description of why signing the image failed. This field is only present if <code>status</code> is <code>FAILED</code>.</p>"""
    status: NotRequired["capo_ecr.types.signing_status.SigningStatus"]
    """<p>The image's signing status. Possible values are:</p> <ul> <li> <p> <code>IN_PROGRESS</code> - Signing is currently in progress.</p> </li> <li> <p> <code>COMPLETE</code> - The signature was successfully generated.</p> </li> <li> <p> <code>FAILED</code> - Signing failed. See <code>failureCode</code> and <code>failureReason</code> for details.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageSigningStatus:
    out: ImageSigningStatus = {}  # type: ignore[typeddict-item]
    if data.get("signingProfileArn") is not None:
        out["signing_profile_arn"] = data["signingProfileArn"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("status") is not None:
        import capo_ecr.types.signing_status

        out["status"] = capo_ecr.types.signing_status._deserialize_aws_json_1_1(
            data["status"]
        )
    return out
