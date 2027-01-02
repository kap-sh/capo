"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeWorkforceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workforce_name


class DescribeWorkforceRequest(TypedDict, closed=True):
    workforce_name: NotRequired["capo_sagemaker.types.workforce_name.WorkforceName"]
    """<p>The name of the private workforce whose access you want to restrict. <code>WorkforceName</code> is automatically set to <code>default</code> when a workforce is created and cannot be modified. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkforceRequest) -> dict:
    out: dict = {}
    if "workforce_name" in value:
        out["WorkforceName"] = value["workforce_name"]
    return out
