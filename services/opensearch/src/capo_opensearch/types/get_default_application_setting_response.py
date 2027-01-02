"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDefaultApplicationSettingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.arn


class GetDefaultApplicationSettingResponse(TypedDict, closed=True):
    application_arn: NotRequired["capo_opensearch.types.arn.ARN"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDefaultApplicationSettingResponse:
    out: GetDefaultApplicationSettingResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    return out
