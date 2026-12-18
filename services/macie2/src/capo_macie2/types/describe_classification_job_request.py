"""Generated from Smithy shape ``com.amazonaws.macie2#DescribeClassificationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class DescribeClassificationJobRequest(TypedDict, closed=True):
    job_id: "capo_macie2.types.__string.__string"
    """<p>The unique identifier for the classification job.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeClassificationJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeClassificationJobRequest:
    out: DescribeClassificationJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    else:
        out["job_id"] = ""
    return out
