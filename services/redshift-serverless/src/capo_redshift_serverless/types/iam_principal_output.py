"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#IamPrincipalOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.iam_role_arn
    import capo_redshift_serverless.types.iam_unique_id


class IamPrincipalOutput(TypedDict, closed=True):
    arn: "capo_redshift_serverless.types.iam_role_arn.IamRoleArn"
    """<p>The ARN of the IAM role or IAM user.</p>"""
    resolved_unique_id: NotRequired[
        "capo_redshift_serverless.types.iam_unique_id.IamUniqueId"
    ]
    """<p>The unique ID that IAM assigned to the principal. Amazon Redshift looks up this ID from the principal ARN when it creates the association. Role IDs begin with <code>AROA</code>, and user IDs begin with <code>AIDA</code>. The association is tied to this ID. A deleted and recreated IAM principal with the same ARN doesn't inherit the previous principal's association. The response omits this field when an idempotent <code>DeleteRoleAssociation</code> request finds no existing association.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: IamPrincipalOutput) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    if "resolved_unique_id" in value:
        out["resolvedUniqueId"] = value["resolved_unique_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> IamPrincipalOutput:
    out: IamPrincipalOutput = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("resolvedUniqueId") is not None:
        out["resolved_unique_id"] = data["resolvedUniqueId"]
    return out
