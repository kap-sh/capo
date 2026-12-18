"""Generated from Smithy shape ``com.amazonaws.braket#GetJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_braket.types.hybrid_job_additional_attribute_names_list
    import capo_braket.types.job_arn


class GetJobRequest(TypedDict, closed=True):
    job_arn: "capo_braket.types.job_arn.JobArn"
    """<p>The ARN of the hybrid job to retrieve.</p>"""
    additional_attribute_names: NotRequired[
        "capo_braket.types.hybrid_job_additional_attribute_names_list.HybridJobAdditionalAttributeNamesList"
    ]
    """<p>A list of attributes to return additional information for. Only the QueueInfo additional attribute name is currently supported. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetJobRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetJobRequest:
    out: GetJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    else:
        out["job_arn"] = ""
    if data.get("additionalAttributeNames") is not None:
        import capo_braket.types.hybrid_job_additional_attribute_names_list

        out["additional_attribute_names"] = (
            capo_braket.types.hybrid_job_additional_attribute_names_list.deserialize_json(
                data["additionalAttributeNames"]
            )
        )
    return out
