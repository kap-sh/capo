"""Generated from Smithy shape ``com.amazonaws.cloudhsm#DeleteHsmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.hsm_arn


class DeleteHsmRequest(TypedDict, closed=True):
    hsm_arn: "capo_cloudhsm.types.hsm_arn.HsmArn"
    """<p>The ARN of the HSM to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteHsmRequest) -> dict:
    out: dict = {}
    out["HsmArn"] = value["hsm_arn"]
    return out
