"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigurationDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config


class QuickAuthenticationConfigurationDetailQuickManagedPublicAuthCodeMember(
    TypedDict, closed=True
):
    QuickManagedPublicAuthCode: "capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config.QuickManagedPublicAuthCodeQuickAuthenticationConfig"


QuickAuthenticationConfigurationDetail: TypeAlias = (
    QuickAuthenticationConfigurationDetailQuickManagedPublicAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: QuickAuthenticationConfigurationDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QuickAuthenticationConfigurationDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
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
            "QuickAuthenticationConfigurationDetail: no variant present"
        )


def deserialize_json(data: dict) -> QuickAuthenticationConfigurationDetail:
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
            "QuickAuthenticationConfigurationDetail: no recognized variant key"
        )
