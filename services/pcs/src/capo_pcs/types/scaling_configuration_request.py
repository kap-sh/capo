"""Generated from Smithy shape ``com.amazonaws.pcs#ScalingConfigurationRequest``."""

from typing_extensions import TypedDict


class ScalingConfigurationRequest(TypedDict, closed=True):
    min_instance_count: "int"
    """<p>The lower bound of the number of instances allowed in the compute fleet.</p>"""
    max_instance_count: "int"
    """<p>The upper bound of the number of instances allowed in the compute fleet.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ScalingConfigurationRequest) -> dict:
    out: dict = {}
    out["minInstanceCount"] = value.get("min_instance_count", 0)
    out["maxInstanceCount"] = value.get("max_instance_count", 0)
    return out
