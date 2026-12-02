"""Generated from Smithy shape ``com.amazonaws.textract#ProjectFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.project_arn


class ProjectFilter(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project to filter by.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProjectFilter) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ProjectFilter:
    out: ProjectFilter = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProjectFilter) -> dict:
    out: dict = {}
    out["ProjectArn"] = value["project_arn"]
    return out


def deserialize_cbor(data: dict) -> ProjectFilter:
    out: ProjectFilter = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    return out
