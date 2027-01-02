"""Generated from Smithy shape ``com.amazonaws.connect#CreateUseCaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.use_case_id


class CreateUseCaseResponse(TypedDict, closed=True):
    use_case_id: NotRequired["capo_connect.types.use_case_id.UseCaseId"]
    """<p>The identifier of the use case.</p>"""
    use_case_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) for the use case.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateUseCaseResponse:
    out: CreateUseCaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("UseCaseId") is not None:
        out["use_case_id"] = data["UseCaseId"]
    if data.get("UseCaseArn") is not None:
        out["use_case_arn"] = data["UseCaseArn"]
    return out
