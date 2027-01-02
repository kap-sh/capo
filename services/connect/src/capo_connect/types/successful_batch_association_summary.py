"""Generated from Smithy shape ``com.amazonaws.connect#SuccessfulBatchAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn


class SuccessfulBatchAssociationSummary(TypedDict, closed=True):
    resource_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the resource that was successfully associated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulBatchAssociationSummary:
    out: SuccessfulBatchAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
