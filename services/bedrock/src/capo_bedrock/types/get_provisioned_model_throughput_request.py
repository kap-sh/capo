"""Generated from Smithy shape ``com.amazonaws.bedrock#GetProvisionedModelThroughputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.provisioned_model_id


class GetProvisionedModelThroughputRequest(TypedDict, closed=True):
    provisioned_model_id: "capo_bedrock.types.provisioned_model_id.ProvisionedModelId"
    """<p>The Amazon Resource Name (ARN) or name of the Provisioned Throughput.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProvisionedModelThroughputRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProvisionedModelThroughputRequest:
    out: GetProvisionedModelThroughputRequest = {}  # type: ignore[typeddict-item]
    if data.get("provisionedModelId") is not None:
        out["provisioned_model_id"] = data["provisionedModelId"]
    else:
        out["provisioned_model_id"] = ""
    return out
