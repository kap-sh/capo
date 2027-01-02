"""Generated from Smithy shape ``com.amazonaws.greengrassv2#EffectiveDeploymentStatusDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.effective_deployment_error_stack
    import capo_greengrassv2.types.effective_deployment_error_type_list


class EffectiveDeploymentStatusDetails(TypedDict, closed=True):
    error_stack: NotRequired[
        "capo_greengrassv2.types.effective_deployment_error_stack.EffectiveDeploymentErrorStack"
    ]
    """<p>Contains an ordered list of short error codes that range from the most generic error to the most specific one. The error codes describe the reason for failure whenever the <code>coreDeviceExecutionStatus</code> is in a failed state. The response will be an empty list if there is no error.</p>"""
    error_types: NotRequired[
        "capo_greengrassv2.types.effective_deployment_error_type_list.EffectiveDeploymentErrorTypeList"
    ]
    """<p>Contains tags which describe the error. You can use the error types to classify errors to assist with remediating the failure. The response will be an empty list if there is no error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EffectiveDeploymentStatusDetails:
    out: EffectiveDeploymentStatusDetails = {}  # type: ignore[typeddict-item]
    if data.get("errorStack") is not None:
        import capo_greengrassv2.types.effective_deployment_error_stack

        out["error_stack"] = (
            capo_greengrassv2.types.effective_deployment_error_stack._deserialize_json(
                data["errorStack"]
            )
        )
    if data.get("errorTypes") is not None:
        import capo_greengrassv2.types.effective_deployment_error_type_list

        out["error_types"] = (
            capo_greengrassv2.types.effective_deployment_error_type_list._deserialize_json(
                data["errorTypes"]
            )
        )
    return out
