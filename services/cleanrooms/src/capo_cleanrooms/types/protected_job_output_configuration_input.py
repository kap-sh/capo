"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobOutputConfigurationInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_member_output_configuration_input


class ProtectedJobOutputConfigurationInputMemberMember(TypedDict, closed=True):
    member: "capo_cleanrooms.types.protected_job_member_output_configuration_input.ProtectedJobMemberOutputConfigurationInput"


ProtectedJobOutputConfigurationInput: TypeAlias = (
    ProtectedJobOutputConfigurationInputMemberMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedJobOutputConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProtectedJobOutputConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "member" in value:
        import capo_cleanrooms.types.protected_job_member_output_configuration_input

        return {
            "member": capo_cleanrooms.types.protected_job_member_output_configuration_input._serialize_json(
                value["member"]
            )
        }
    else:
        raise SerializationError(
            "ProtectedJobOutputConfigurationInput: no variant present"
        )
