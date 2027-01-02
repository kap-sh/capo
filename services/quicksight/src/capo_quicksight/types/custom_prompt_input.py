"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomPromptInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.custom_prompt_input_parameters
    import capo_quicksight.types.custom_prompt_profile


class CustomPromptInputExistingPromptMember(TypedDict, closed=True):
    ExistingPrompt: "capo_quicksight.types.custom_prompt_profile.CustomPromptProfile"


class CustomPromptInputNewPromptMember(TypedDict, closed=True):
    NewPrompt: "capo_quicksight.types.custom_prompt_input_parameters.CustomPromptInputParameters"


CustomPromptInput: TypeAlias = (
    CustomPromptInputExistingPromptMember
    | CustomPromptInputNewPromptMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomPromptInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomPromptInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ExistingPrompt" in value:
        import capo_quicksight.types.custom_prompt_profile

        return {
            "ExistingPrompt": capo_quicksight.types.custom_prompt_profile._serialize_json(
                value["ExistingPrompt"]
            )
        }
    elif "NewPrompt" in value:
        import capo_quicksight.types.custom_prompt_input_parameters

        return {
            "NewPrompt": capo_quicksight.types.custom_prompt_input_parameters._serialize_json(
                value["NewPrompt"]
            )
        }
    else:
        raise SerializationError("CustomPromptInput: no variant present")
