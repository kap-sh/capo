"""Generated from Smithy shape ``com.amazonaws.cloudtrail#GetTrailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.trail


class GetTrailResponse(TypedDict, closed=True):
    trail: NotRequired["capo_cloudtrail.types.trail.Trail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTrailResponse:
    out: GetTrailResponse = {}  # type: ignore[typeddict-item]
    if data.get("Trail") is not None:
        import capo_cloudtrail.types.trail

        out["trail"] = capo_cloudtrail.types.trail._deserialize_aws_json_1_1(
            data["Trail"]
        )
    return out
