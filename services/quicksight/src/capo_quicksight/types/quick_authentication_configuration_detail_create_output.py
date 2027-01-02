"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigurationDetailCreateOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError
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
def _deserialize_json(data: dict) -> QuickAuthenticationConfigurationDetailCreateOutput:
    if data.get("QuickManagedPublicAuthCode") is not None:
        import capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config

        return {
            "QuickManagedPublicAuthCode": capo_quicksight.types.quick_managed_public_auth_code_quick_authentication_config._deserialize_json(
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
