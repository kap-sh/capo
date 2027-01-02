"""Generated from Smithy shape ``com.amazonaws.personalize#CreateFilterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class CreateFilterResponse(TypedDict, closed=True):
    filter_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the new filter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateFilterResponse:
    out: CreateFilterResponse = {}  # type: ignore[typeddict-item]
    if data.get("filterArn") is not None:
        out["filter_arn"] = data["filterArn"]
    return out
