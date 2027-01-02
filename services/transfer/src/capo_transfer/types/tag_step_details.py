"""Generated from Smithy shape ``com.amazonaws.transfer#TagStepDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.s3_tags
    import capo_transfer.types.source_file_location
    import capo_transfer.types.workflow_step_name


class TagStepDetails(TypedDict, closed=True):
    name: NotRequired["capo_transfer.types.workflow_step_name.WorkflowStepName"]
    """<p>The name of the step, used as an identifier.</p>"""
    tags: NotRequired["capo_transfer.types.s3_tags.S3Tags"]
    """<p>Array that contains from 1 to 10 key/value pairs.</p>"""
    source_file_location: NotRequired[
        "capo_transfer.types.source_file_location.SourceFileLocation"
    ]
    """<p>Specifies which file to use as input to the workflow step: either the output from the previous step, or the originally uploaded file for the workflow.</p> <ul> <li> <p>To use the previous file as the input, enter <code>${previous.file}</code>. In this case, this workflow step uses the output file from the previous workflow step as input. This is the default value.</p> </li> <li> <p>To use the originally uploaded file location as input for this step, enter <code>${original.file}</code>.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagStepDetails) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "tags" in value:
        import capo_transfer.types.s3_tags

        out["Tags"] = capo_transfer.types.s3_tags._serialize_aws_json_1_1(value["tags"])
    if "source_file_location" in value:
        out["SourceFileLocation"] = value["source_file_location"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> TagStepDetails:
    out: TagStepDetails = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Tags") is not None:
        import capo_transfer.types.s3_tags

        out["tags"] = capo_transfer.types.s3_tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    if data.get("SourceFileLocation") is not None:
        out["source_file_location"] = data["SourceFileLocation"]
    return out
