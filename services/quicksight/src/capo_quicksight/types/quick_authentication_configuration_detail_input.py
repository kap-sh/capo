"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigurationDetailInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.quick_managed_auth_code_quick_authentication_config_input


class QuickAuthenticationConfigurationDetailInputQuickManagedPublicAuthCodeMember(
    TypedDict, closed=True
):
    QuickManagedPublicAuthCode: "capo_quicksight.types.quick_managed_auth_code_quick_authentication_config_input.QuickManagedAuthCodeQuickAuthenticationConfigInput"


QuickAuthenticationConfigurationDetailInput: TypeAlias = (
    QuickAuthenticationConfigurationDetailInputQuickManagedPublicAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: QuickAuthenticationConfigurationDetailInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QuickAuthenticationConfigurationDetailInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "QuickManagedPublicAuthCode" in value:
        import capo_quicksight.types.quick_managed_auth_code_quick_authentication_config_input

        return {
            "QuickManagedPublicAuthCode": capo_quicksight.types.quick_managed_auth_code_quick_authentication_config_input._serialize_json(
                value["QuickManagedPublicAuthCode"]
            )
        }
    else:
        raise SerializationError(
            "QuickAuthenticationConfigurationDetailInput: no variant present"
        )
