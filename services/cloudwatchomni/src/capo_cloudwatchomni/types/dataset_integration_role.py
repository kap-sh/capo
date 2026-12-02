"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DatasetIntegrationRole``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.arn


class DatasetIntegrationRole(TypedDict, closed=True):
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of the dataset integration role in the target account."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DatasetIntegrationRole) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


def deserialize_cbor(data: dict) -> DatasetIntegrationRole:
    out: DatasetIntegrationRole = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
