"""Generated from Smithy shape ``com.amazonaws.mturk#GetHITResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.hit


class GetHITResponse(TypedDict, closed=True):
    hit: NotRequired["capo_mturk.types.hit.HIT"]
    """<p> Contains the requested HIT data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetHITResponse:
    out: GetHITResponse = {}  # type: ignore[typeddict-item]
    if data.get("HIT") is not None:
        import capo_mturk.types.hit

        out["hit"] = capo_mturk.types.hit._deserialize_aws_json_1_1(data["HIT"])
    return out
