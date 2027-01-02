"""Generated from Smithy shape ``com.amazonaws.workspaces#IamProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.arn


class IamProperties(TypedDict, closed=True):
    workspace_iam_role_arn: NotRequired["capo_workspaces.types.arn.ARN"]
    """<p>The ARN of the IAM role that the WorkSpace assumes to obtain short-lived credentials.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IamProperties) -> dict:
    out: dict = {}
    if "workspace_iam_role_arn" in value:
        out["WorkspaceIamRoleArn"] = value["workspace_iam_role_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> IamProperties:
    out: IamProperties = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceIamRoleArn") is not None:
        out["workspace_iam_role_arn"] = data["WorkspaceIamRoleArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IamProperties) -> dict:
    out: dict = {}
    if "workspace_iam_role_arn" in value:
        out["WorkspaceIamRoleArn"] = value["workspace_iam_role_arn"]
    return out


def _deserialize_cbor(data: dict) -> IamProperties:
    out: IamProperties = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceIamRoleArn") is not None:
        out["workspace_iam_role_arn"] = data["WorkspaceIamRoleArn"]
    return out
