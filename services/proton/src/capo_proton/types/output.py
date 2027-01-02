"""Generated from Smithy shape ``com.amazonaws.proton#Output``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.output_key
    import capo_proton.types.output_value_string


class Output(TypedDict, closed=True):
    key: NotRequired["capo_proton.types.output_key.OutputKey"]
    """<p>The output key.</p>"""
    value_string: NotRequired["capo_proton.types.output_value_string.OutputValueString"]
    """<p>The output value.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Output) -> dict:
    out: dict = {}
    if "key" in value:
        out["key"] = value["key"]
    if "value_string" in value:
        out["valueString"] = value["value_string"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Output:
    out: Output = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("valueString") is not None:
        out["value_string"] = data["valueString"]
    return out
