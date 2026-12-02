"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#IamPrincipalInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.iam_role_arn


class IamPrincipalInput(TypedDict, closed=True):
    arn: "capo_redshift_serverless.types.iam_role_arn.IamRoleArn"
    """<p>The ARN of the IAM role or IAM user. The principal must be in the same account as the caller.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: IamPrincipalInput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> IamPrincipalInput:
    out: IamPrincipalInput = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
