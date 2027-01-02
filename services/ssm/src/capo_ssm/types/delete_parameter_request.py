"""Generated from Smithy shape ``com.amazonaws.ssm#DeleteParameterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ps_parameter_name


class DeleteParameterRequest(TypedDict, closed=True):
    name: "capo_ssm.types.ps_parameter_name.PSParameterName"
    """<p>The name of the parameter to delete.</p> <note> <p>You can't enter the Amazon Resource Name (ARN) for a parameter, only the parameter name itself.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteParameterRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    return out
