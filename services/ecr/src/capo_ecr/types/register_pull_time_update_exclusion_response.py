"""Generated from Smithy shape ``com.amazonaws.ecr#RegisterPullTimeUpdateExclusionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.creation_timestamp
    import capo_ecr.types.principal_arn


class RegisterPullTimeUpdateExclusionResponse(TypedDict, closed=True):
    principal_arn: NotRequired["capo_ecr.types.principal_arn.PrincipalArn"]
    """<p>The ARN of the IAM principal that was added to the pull time update exclusion list.</p>"""
    created_at: NotRequired["capo_ecr.types.creation_timestamp.CreationTimestamp"]
    """<p>The date and time, expressed in standard JavaScript date format, when the exclusion was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegisterPullTimeUpdateExclusionResponse:
    out: RegisterPullTimeUpdateExclusionResponse = {}  # type: ignore[typeddict-item]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    if data.get("createdAt") is not None:
        import capo_ecr.types.creation_timestamp

        out["created_at"] = capo_ecr.types.creation_timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    return out
