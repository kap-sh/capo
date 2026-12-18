"""Generated from Smithy shape ``com.amazonaws.iot#DescribeJobTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_template_id


class DescribeJobTemplateRequest(TypedDict, closed=True):
    job_template_id: "capo_iot.types.job_template_id.JobTemplateId"
    """<p>The unique identifier of the job template.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeJobTemplateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeJobTemplateRequest:
    out: DescribeJobTemplateRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplateId") is not None:
        out["job_template_id"] = data["jobTemplateId"]
    else:
        out["job_template_id"] = ""
    return out
