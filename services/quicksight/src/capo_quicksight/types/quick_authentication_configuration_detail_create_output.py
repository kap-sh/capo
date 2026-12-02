"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigurationDetailCreateOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config


class QuickAuthenticationConfigurationDetailCreateOutputQuickManagedPublicAuthCodeMember(
    TypedDict, closed=True
):
    QuickManagedPublicAuthCode: "capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config.QuickManagedPublicAuthCodeQuickAuthenticationConfig"


QuickAuthenticationConfigurationDetailCreateOutput: TypeAlias = (
    QuickAuthenticationConfigurationDetailCreateOutputQuickManagedPublicAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: QuickAuthenticationConfigurationDetailCreateOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QuickAuthenticationConfigurationDetailCreateOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "QuickManagedPublicAuthCode" in value:
        import capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config

        return {
            "QuickManagedPublicAuthCode": capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config.serialize_json(
                value["QuickManagedPublicAuthCode"]
            )
        }
    else:
        raise SerializationError(
            "QuickAuthenticationConfigurationDetailCreateOutput: no variant present"
        )


def deserialize_json(data: dict) -> QuickAuthenticationConfigurationDetailCreateOutput:
    if data.get("QuickManagedPublicAuthCode") is not None:
        import capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config

        return {
            "QuickManagedPublicAuthCode": capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config.deserialize_json(
                data["QuickManagedPublicAuthCode"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "QuickAuthenticationConfigurationDetailCreateOutput: no recognized variant key"
        )
