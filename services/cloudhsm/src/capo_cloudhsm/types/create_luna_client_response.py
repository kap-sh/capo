"""Generated from Smithy shape ``com.amazonaws.cloudhsm#CreateLunaClientResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.client_arn


class CreateLunaClientResponse(TypedDict, closed=True):
    client_arn: NotRequired["capo_cloudhsm.types.client_arn.ClientArn"]
    """<p>The ARN of the client.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateLunaClientResponse:
    out: CreateLunaClientResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClientArn") is not None:
        out["client_arn"] = data["ClientArn"]
    return out
