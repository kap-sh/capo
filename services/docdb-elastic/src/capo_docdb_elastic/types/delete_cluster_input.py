"""Generated from Smithy shape ``com.amazonaws.docdbelastic#DeleteClusterInput``."""

from typing_extensions import TypedDict


class DeleteClusterInput(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The ARN identifier of the elastic cluster that is to be deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteClusterInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteClusterInput:
    out: DeleteClusterInput = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    else:
        out["cluster_arn"] = ""
    return out
