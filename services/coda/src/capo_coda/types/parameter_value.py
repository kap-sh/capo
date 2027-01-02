"""Generated from Smithy shape ``com.amazonaws.coda#ParameterValue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_parameter_value
    import capo_coda.types.parameter_name


class ParameterValue(TypedDict, closed=True):
    name: "capo_coda.types.parameter_name.ParameterName"
    """<p>The name of the parameter, which must match one of the capability's parameter definitions.</p>"""
    value: "capo_coda.types.capability_parameter_value.CapabilityParameterValue"
    """<p>The value of the parameter, which must match the parameter's declared type.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ParameterValue) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> ParameterValue:
    out: ParameterValue = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out


def _redact_sensitive(value: ParameterValue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
