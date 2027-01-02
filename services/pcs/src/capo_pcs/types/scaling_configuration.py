"""Generated from Smithy shape ``com.amazonaws.pcs#ScalingConfiguration``."""

from typing_extensions import TypedDict


class ScalingConfiguration(TypedDict, closed=True):
    min_instance_count: "int"
    """<p>The lower bound of the number of instances allowed in the compute fleet.</p>"""
    max_instance_count: "int"
    """<p>The upper bound of the number of instances allowed in the compute fleet.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ScalingConfiguration:
    out: ScalingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("minInstanceCount") is not None:
        out["min_instance_count"] = data["minInstanceCount"]
    else:
        out["min_instance_count"] = 0
    if data.get("maxInstanceCount") is not None:
        out["max_instance_count"] = data["maxInstanceCount"]
    else:
        out["max_instance_count"] = 0
    return out
