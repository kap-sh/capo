"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SubjectTokenSourceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.credential_broker_self_subject_token_source
    import capo_credentialbroker_control.types.credential_provider_arn


class SubjectTokenSourceConfigurationIamIdentityCenterMember(TypedDict, closed=True):
    iamIdentityCenter: "None"


class SubjectTokenSourceConfigurationCredentialProviderMember(TypedDict, closed=True):
    credentialProvider: "capo_credentialbroker_control.types.credential_provider_arn.CredentialProviderArn"


class SubjectTokenSourceConfigurationCredentialProviderSelfMember(
    TypedDict, closed=True
):
    credentialProviderSelf: "capo_credentialbroker_control.types.credential_broker_self_subject_token_source.CredentialBrokerSelfSubjectTokenSource"


SubjectTokenSourceConfiguration: TypeAlias = (
    SubjectTokenSourceConfigurationIamIdentityCenterMember
    | SubjectTokenSourceConfigurationCredentialProviderMember
    | SubjectTokenSourceConfigurationCredentialProviderSelfMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SubjectTokenSourceConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SubjectTokenSourceConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "iamIdentityCenter" in value:
        return {"iamIdentityCenter": {}}
    elif "credentialProvider" in value:
        return {"credentialProvider": value["credentialProvider"]}
    elif "credentialProviderSelf" in value:
        import capo_credentialbroker_control.types.credential_broker_self_subject_token_source

        return {
            "credentialProviderSelf": capo_credentialbroker_control.types.credential_broker_self_subject_token_source._serialize_json(
                value["credentialProviderSelf"]
            )
        }
    else:
        raise SerializationError("SubjectTokenSourceConfiguration: no variant present")


def _deserialize_json(data: dict) -> SubjectTokenSourceConfiguration:
    if data.get("iamIdentityCenter") is not None:
        return {"iamIdentityCenter": None}
    elif data.get("credentialProvider") is not None:
        return {"credentialProvider": data["credentialProvider"]}
    elif data.get("credentialProviderSelf") is not None:
        import capo_credentialbroker_control.types.credential_broker_self_subject_token_source

        return {
            "credentialProviderSelf": capo_credentialbroker_control.types.credential_broker_self_subject_token_source._deserialize_json(
                data["credentialProviderSelf"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "SubjectTokenSourceConfiguration: no recognized variant key"
        )
