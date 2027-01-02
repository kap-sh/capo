"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.rsi_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_emr_containers.types.rsi_arn.RsiArn"
    """<p>The ARN of tagged resources.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    return out
