"""Generated from Smithy shape ``com.amazonaws.controltower#EnabledBaselineParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.enabled_baseline_parameter_document


class EnabledBaselineParameter(TypedDict, closed=True):
    key: "str"
    """<p>A string denoting the parameter key.</p>"""
    value: "capo_controltower.types.enabled_baseline_parameter_document.EnabledBaselineParameterDocument"
    """<p>A low-level <code>Document</code> object of any type (for example, a Java Object).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnabledBaselineParameter) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["value"] = value["value"]
    return out
