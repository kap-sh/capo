"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeModelVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.model_version


class DescribeModelVersionRequest(TypedDict, closed=True):
    model_name: "capo_lookoutequipment.types.model_name.ModelName"
    """<p>The name of the machine learning model that this version belongs to.</p>"""
    model_version: "capo_lookoutequipment.types.model_version.ModelVersion"
    """<p>The version of the machine learning model.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeModelVersionRequest) -> dict:
    out: dict = {}
    out["ModelName"] = value["model_name"]
    out["ModelVersion"] = value["model_version"]
    return out
