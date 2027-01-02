"""Generated from Smithy shape ``com.amazonaws.textract#ProjectSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.date_time
    import capo_textract.types.project_arn
    import capo_textract.types.project_name


class ProjectSummary(TypedDict, closed=True):
    project_arn: "capo_textract.types.project_arn.ProjectArn"
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    project_name: NotRequired["capo_textract.types.project_name.ProjectName"]
    """<p>The name of the project.</p>"""
    creation_time: "capo_textract.types.date_time.DateTime"
    """<p>The date and time that the project was created.</p>"""
    last_modified_time: NotRequired["capo_textract.types.date_time.DateTime"]
    """<p>The date and time that the project was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProjectSummary:
    out: ProjectSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedTime") is not None:
        import capo_textract.types.date_time

        out["last_modified_time"] = (
            capo_textract.types.date_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProjectSummary:
    out: ProjectSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProjectArn") is not None:
        out["project_arn"] = data["ProjectArn"]
    else:
        out["project_arn"] = ""
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("CreationTime") is not None:
        import capo_textract.types.date_time

        out["creation_time"] = capo_textract.types.date_time._deserialize_cbor(
            data["CreationTime"]
        )
    else:
        import datetime

        out["creation_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastModifiedTime") is not None:
        import capo_textract.types.date_time

        out["last_modified_time"] = capo_textract.types.date_time._deserialize_cbor(
            data["LastModifiedTime"]
        )
    return out
