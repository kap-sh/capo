"""Generated from Smithy shape ``com.amazonaws.textract#DeleteProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.project_arn


class DeleteProjectRequest(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteProjectRequest) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteProjectRequest) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    return out
