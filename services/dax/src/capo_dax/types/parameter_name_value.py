"""Generated from Smithy shape ``com.amazonaws.dax#ParameterNameValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.string


class ParameterNameValue(TypedDict, closed=True):
    parameter_name: NotRequired["capo_dax.types.string.String"]
    """<p>The name of the parameter.</p>"""
    parameter_value: NotRequired["capo_dax.types.string.String"]
    """<p>The value of the parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterNameValue) -> dict:
    out: dict = {}
    if "parameter_name" in value:
        out["ParameterName"] = value["parameter_name"]
    if "parameter_value" in value:
        out["ParameterValue"] = value["parameter_value"]
    return out
