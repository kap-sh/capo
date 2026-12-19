"""Generated from Smithy shape ``com.amazonaws.coda#DelegationCapabilityParameter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_arn
    import capo_coda.types.parameter_value_list
    import capo_coda.types.role_name


class DelegationCapabilityParameter(TypedDict, closed=True):
    capability_arn: "capo_coda.types.capability_arn.CapabilityArn"
    """<p>The ARN of the capability that the entry applies to.</p>"""
    parameters: NotRequired["capo_coda.types.parameter_value_list.ParameterValueList"]
    """<p>Values for the capability's parameters, each naming one of its parameter definitions. You can set this member only on CreateDelegation, and the values cannot be changed after creation.</p>"""
    role_name: NotRequired["capo_coda.types.role_name.RoleName"]
    """<p>The name of the IAM role to provision in linked accounts for the capability. On CreateDelegation, the name replaces the capability's <code>DefaultRoleName</code>. On AcceptDelegation, it replaces the name set on CreateDelegation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationCapabilityParameter) -> dict:
    out: dict = {}
    out["CapabilityArn"] = value["capability_arn"]
    if "parameters" in value:
        import capo_coda.types.parameter_value_list

        out["Parameters"] = capo_coda.types.parameter_value_list.serialize_aws_json_1_0(
            value["parameters"]
        )
    if "role_name" in value:
        out["RoleName"] = value["role_name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> DelegationCapabilityParameter:
    out: DelegationCapabilityParameter = {}  # type: ignore[typeddict-item]
    if data.get("CapabilityArn") is not None:
        out["capability_arn"] = data["CapabilityArn"]
    else:
        out["capability_arn"] = ""
    if data.get("Parameters") is not None:
        import capo_coda.types.parameter_value_list

        out["parameters"] = (
            capo_coda.types.parameter_value_list.deserialize_aws_json_1_0(
                data["Parameters"]
            )
        )
    if data.get("RoleName") is not None:
        out["role_name"] = data["RoleName"]
    return out


def redact_sensitive(value: DelegationCapabilityParameter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parameters" in value:
        import capo_coda.types.parameter_value_list

        out["parameters"] = capo_coda.types.parameter_value_list.redact_sensitive(
            value["parameters"]
        )
    return out
