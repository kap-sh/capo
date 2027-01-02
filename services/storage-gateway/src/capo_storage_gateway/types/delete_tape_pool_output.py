"""Generated from Smithy shape ``com.amazonaws.storagegateway#DeleteTapePoolOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.pool_arn


class DeleteTapePoolOutput(TypedDict, closed=True):
    pool_arn: NotRequired["capo_storage_gateway.types.pool_arn.PoolARN"]
    """<p>The Amazon Resource Name (ARN) of the custom tape pool being deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTapePoolOutput:
    out: DeleteTapePoolOutput = {}  # type: ignore[typeddict-item]
    if data.get("PoolARN") is not None:
        out["pool_arn"] = data["PoolARN"]
    return out
