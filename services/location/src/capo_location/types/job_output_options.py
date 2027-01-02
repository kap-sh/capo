"""Generated from Smithy shape ``com.amazonaws.location#JobOutputOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.job_output_format
    import capo_location.types.job_output_location


class JobOutputOptions(TypedDict, closed=True):
    format: "capo_location.types.job_output_format.JobOutputFormat"
    """<p>Output data format. Currently only "Parquet" is supported.</p>"""
    location: "capo_location.types.job_output_location.JobOutputLocation"
    """<p>S3 ARN or URI where output files will be written.</p> <note> <p>The Amazon S3 bucket must exist in the same Amazon Web Services region where you plan to run your job.</p> </note>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JobOutputOptions) -> dict:
    out: dict = {}
    out["Format"] = value["format"]
    out["Location"] = value["location"]
    return out


def _deserialize_json(data: dict) -> JobOutputOptions:
    out: JobOutputOptions = {}  # type: ignore[typeddict-item]
    if data.get("Format") is not None:
        out["format"] = data["Format"]
    else:
        out["format"] = ""
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    else:
        out["location"] = ""
    return out
