"""Generated from Smithy shape ``com.amazonaws.cloudhsm#CreateHsmResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.hsm_arn


class CreateHsmResponse(TypedDict, closed=True):
    hsm_arn: NotRequired["capo_cloudhsm.types.hsm_arn.HsmArn"]
    """<p>The ARN of the HSM.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateHsmResponse:
    out: CreateHsmResponse = {}  # type: ignore[typeddict-item]
    if data.get("HsmArn") is not None:
        out["hsm_arn"] = data["HsmArn"]
    return out
