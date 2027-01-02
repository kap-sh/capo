"""Generated from Smithy shape ``com.amazonaws.storagegateway#CreateTapePoolOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.pool_arn


class CreateTapePoolOutput(TypedDict, closed=True):
    pool_arn: NotRequired["capo_storage_gateway.types.pool_arn.PoolARN"]
    """<p>The unique Amazon Resource Name (ARN) that represents the custom tape pool. Use the <a>ListTapePools</a> operation to return a list of tape pools for your account and Amazon Web Services Region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTapePoolOutput:
    out: CreateTapePoolOutput = {}  # type: ignore[typeddict-item]
    if data.get("PoolARN") is not None:
        out["pool_arn"] = data["PoolARN"]
    return out
