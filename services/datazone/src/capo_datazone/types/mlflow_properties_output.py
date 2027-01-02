"""Generated from Smithy shape ``com.amazonaws.datazone#MlflowPropertiesOutput``."""

from typing_extensions import NotRequired, TypedDict


class MlflowPropertiesOutput(TypedDict, closed=True):
    tracking_server_arn: NotRequired["str"]
    """<p>The tracking server ARN as part of the MLflow properties of a connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MlflowPropertiesOutput:
    out: MlflowPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("trackingServerArn") is not None:
        out["tracking_server_arn"] = data["trackingServerArn"]
    return out
