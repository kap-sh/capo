"""Generated from Smithy shape ``com.amazonaws.textract#CreateProjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.project_arn
    import capo_textract.types.project_status


class CreateProjectResponse(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project that was created.</p>"""
    status: NotRequired["capo_textract.types.project_status.ProjectStatus"]
    """<p>The status of the project, indicating whether creation completed successfully or failed.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateProjectResponse) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    if "status" in value:
        import capo_textract.types.project_status

        out["Status"] = capo_textract.types.project_status.serialize_aws_json_1_1(
            value["status"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateProjectResponse:
    out: CreateProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("Status") is not None:
        import capo_textract.types.project_status

        out["status"] = capo_textract.types.project_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProjectResponse) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    if "status" in value:
        import capo_textract.types.project_status

        out["Status"] = capo_textract.types.project_status.serialize_cbor(
            value["status"]
        )
    return out


def deserialize_cbor(data: dict) -> CreateProjectResponse:
    out: CreateProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("Status") is not None:
        import capo_textract.types.project_status

        out["status"] = capo_textract.types.project_status.deserialize_cbor(
            data["Status"]
        )
    return out
