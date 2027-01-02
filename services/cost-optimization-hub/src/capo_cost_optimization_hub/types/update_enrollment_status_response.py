"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#UpdateEnrollmentStatusResponse``."""

from typing_extensions import NotRequired, TypedDict


class UpdateEnrollmentStatusResponse(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The enrollment status of the account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateEnrollmentStatusResponse:
    out: UpdateEnrollmentStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
