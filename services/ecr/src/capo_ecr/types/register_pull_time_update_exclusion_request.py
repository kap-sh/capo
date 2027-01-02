"""Generated from Smithy shape ``com.amazonaws.ecr#RegisterPullTimeUpdateExclusionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.principal_arn


class RegisterPullTimeUpdateExclusionRequest(TypedDict, closed=True):
    principal_arn: "capo_ecr.types.principal_arn.PrincipalArn"
    """<p>The ARN of the IAM principal to exclude from having image pull times recorded.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegisterPullTimeUpdateExclusionRequest) -> dict:
    out: dict = {}
    out["principalArn"] = value["principal_arn"]
    return out
