"""Generated from Smithy shape ``com.amazonaws.apiportal#AuthorizationConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError, SerializationError
from capo_apiportal.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_apiportal.types.cognito_config
    import capo_apiportal.types.none


class AuthorizationConfigNoneMember(TypedDict, closed=True):
    none: "capo_apiportal.types.none.None_"


class AuthorizationConfigCognitoConfigMember(TypedDict, closed=True):
    cognitoConfig: "capo_apiportal.types.cognito_config.CognitoConfig"


AuthorizationConfig: TypeAlias = (
    AuthorizationConfigNoneMember
    | AuthorizationConfigCognitoConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AuthorizationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "none" in value:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none._serialize_json(value["none"])}
    elif "cognitoConfig" in value:
        import capo_apiportal.types.cognito_config

        return {
            "cognitoConfig": capo_apiportal.types.cognito_config._serialize_json(
                value["cognitoConfig"]
            )
        }
    else:
        raise SerializationError("AuthorizationConfig: no variant present")


def _deserialize_json(data: dict) -> AuthorizationConfig:
    if data.get("none") is not None:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none._deserialize_json(data["none"])}
    elif data.get("cognitoConfig") is not None:
        import capo_apiportal.types.cognito_config

        return {
            "cognitoConfig": capo_apiportal.types.cognito_config._deserialize_json(
                data["cognitoConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AuthorizationConfig: no recognized variant key")
