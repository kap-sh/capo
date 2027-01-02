"""Generated from Smithy shape ``com.amazonaws.socialmessaging#CreateWhatsAppFlowOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_flow_id
    import capo_socialmessaging.types.validation_error_list


class CreateWhatsAppFlowOutput(TypedDict, closed=True):
    flow_id: NotRequired["capo_socialmessaging.types.meta_flow_id.MetaFlowId"]
    """<p>The unique identifier assigned to the Flow by Meta.</p>"""
    validation_errors: NotRequired[
        "capo_socialmessaging.types.validation_error_list.ValidationErrorList"
    ]
    """<p>A list of validation errors returned by Meta, if any. Validation errors must be resolved before the Flow can be published.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWhatsAppFlowOutput:
    out: CreateWhatsAppFlowOutput = {}  # type: ignore[typeddict-item]
    if data.get("flowId") is not None:
        out["flow_id"] = data["flowId"]
    if data.get("validationErrors") is not None:
        import capo_socialmessaging.types.validation_error_list

        out["validation_errors"] = (
            capo_socialmessaging.types.validation_error_list._deserialize_json(
                data["validationErrors"]
            )
        )
    return out
