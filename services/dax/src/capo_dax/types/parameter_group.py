"""Generated from Smithy shape ``com.amazonaws.dax#ParameterGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.string


class ParameterGroup(TypedDict, closed=True):
    parameter_group_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the parameter group.</p>"""
    description: NotRequired["capo_dax.types.string.String"]
    """<p>A description of the parameter group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ParameterGroup:
    out: ParameterGroup = {}  # type: ignore[typeddict-item]
    if data.get("ParameterGroupName") is not None:
        out["parameter_group_name"] = data["ParameterGroupName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
