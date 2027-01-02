"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#GetGeneratedPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_accessanalyzer.types.generated_policy_result
    import capo_accessanalyzer.types.job_details


class GetGeneratedPolicyResponse(TypedDict, closed=True):
    job_details: "capo_accessanalyzer.types.job_details.JobDetails"
    """<p>A <code>GeneratedPolicyDetails</code> object that contains details about the generated policy.</p>"""
    generated_policy_result: (
        "capo_accessanalyzer.types.generated_policy_result.GeneratedPolicyResult"
    )
    """<p>A <code>GeneratedPolicyResult</code> object that contains the generated policies and associated details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGeneratedPolicyResponse:
    out: GetGeneratedPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobDetails") is not None:
        import capo_accessanalyzer.types.job_details

        out["job_details"] = capo_accessanalyzer.types.job_details._deserialize_json(
            data["jobDetails"]
        )
    else:
        raise DeserializationError("GetGeneratedPolicyResponse.job_details required")
    if data.get("generatedPolicyResult") is not None:
        import capo_accessanalyzer.types.generated_policy_result

        out["generated_policy_result"] = (
            capo_accessanalyzer.types.generated_policy_result._deserialize_json(
                data["generatedPolicyResult"]
            )
        )
    else:
        raise DeserializationError(
            "GetGeneratedPolicyResponse.generated_policy_result required"
        )
    return out
