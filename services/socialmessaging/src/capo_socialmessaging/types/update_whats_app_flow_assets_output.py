"""Generated from Smithy shape ``com.amazonaws.socialmessaging#UpdateWhatsAppFlowAssetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.validation_error_list


class UpdateWhatsAppFlowAssetsOutput(TypedDict, closed=True):
    validation_errors: NotRequired[
        "capo_socialmessaging.types.validation_error_list.ValidationErrorList"
    ]
    """<p>A list of validation errors returned by Meta, if any. Validation errors must be resolved before the Flow can be published.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateWhatsAppFlowAssetsOutput:
    out: UpdateWhatsAppFlowAssetsOutput = {}  # type: ignore[typeddict-item]
    if data.get("validationErrors") is not None:
        import capo_socialmessaging.types.validation_error_list

        out["validation_errors"] = (
            capo_socialmessaging.types.validation_error_list._deserialize_json(
                data["validationErrors"]
            )
        )
    return out
