"""Generated from Smithy shape ``com.amazonaws.cloudformation#ParameterDeclaration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.description
    import capo_cloudformation.types.no_echo
    import capo_cloudformation.types.parameter_constraints
    import capo_cloudformation.types.parameter_key
    import capo_cloudformation.types.parameter_type
    import capo_cloudformation.types.parameter_value


class ParameterDeclaration(TypedDict, closed=True):
    parameter_key: NotRequired["capo_cloudformation.types.parameter_key.ParameterKey"]
    """<p>The name that's associated with the parameter.</p>"""
    default_value: NotRequired[
        "capo_cloudformation.types.parameter_value.ParameterValue"
    ]
    """<p>The default value of the parameter.</p>"""
    parameter_type: NotRequired[
        "capo_cloudformation.types.parameter_type.ParameterType"
    ]
    """<p>The type of parameter.</p>"""
    no_echo: NotRequired["capo_cloudformation.types.no_echo.NoEcho"]
    """<p>Flag that indicates whether the parameter value is shown as plain text in logs and in the Amazon Web Services Management Console.</p>"""
    description: NotRequired["capo_cloudformation.types.description.Description"]
    """<p>The description that's associate with the parameter.</p>"""
    parameter_constraints: NotRequired[
        "capo_cloudformation.types.parameter_constraints.ParameterConstraints"
    ]
    """<p>The criteria that CloudFormation uses to validate parameter values.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ParameterDeclaration:
    out: ParameterDeclaration = {}  # type: ignore[typeddict-item]
    child_parameter_key = el.find("ParameterKey")
    if child_parameter_key is not None:
        out["parameter_key"] = str(child_parameter_key.text or "")
    child_default_value = el.find("DefaultValue")
    if child_default_value is not None:
        out["default_value"] = str(child_default_value.text or "")
    child_parameter_type = el.find("ParameterType")
    if child_parameter_type is not None:
        out["parameter_type"] = str(child_parameter_type.text or "")
    child_no_echo = el.find("NoEcho")
    if child_no_echo is not None:
        out["no_echo"] = (child_no_echo.text or "").lower() == "true"
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_parameter_constraints = el.find("ParameterConstraints")
    if child_parameter_constraints is not None:
        import capo_cloudformation.types.parameter_constraints

        out["parameter_constraints"] = (
            capo_cloudformation.types.parameter_constraints._deserialize_query(
                child_parameter_constraints
            )
        )
    return out
