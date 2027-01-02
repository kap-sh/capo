"""Generated from Smithy shape ``com.amazonaws.workmail#CreateIdentityCenterApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.application_arn


class CreateIdentityCenterApplicationResponse(TypedDict, closed=True):
    application_arn: NotRequired["capo_workmail.types.application_arn.ApplicationArn"]
    """<p> The Amazon Resource Name (ARN) of the application. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateIdentityCenterApplicationResponse:
    out: CreateIdentityCenterApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    return out
