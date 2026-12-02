"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigurationSummaryDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError, SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary
    import capo_quicksight.types.external_idp_public_auth_code_authorizing_config


class IdpAuthorizingConfigurationSummaryDetailExternalIdpPublicAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpPublicAuthCode: "capo_quicksight.types.external_idp_public_auth_code_authorizing_config.ExternalIdpPublicAuthCodeAuthorizingConfig"


class IdpAuthorizingConfigurationSummaryDetailExternalIdpConfidentialAuthCodeMember(
    TypedDict, closed=True
):
    ExternalIdpConfidentialAuthCode: "capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary.ExternalIdpConfidentialAuthCodeAuthorizingConfigSummary"


IdpAuthorizingConfigurationSummaryDetail: TypeAlias = (
    IdpAuthorizingConfigurationSummaryDetailExternalIdpPublicAuthCodeMember
    | IdpAuthorizingConfigurationSummaryDetailExternalIdpConfidentialAuthCodeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: IdpAuthorizingConfigurationSummaryDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdpAuthorizingConfigurationSummaryDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ExternalIdpPublicAuthCode" in value:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config.serialize_json(
                value["ExternalIdpPublicAuthCode"]
            )
        }
    elif "ExternalIdpConfidentialAuthCode" in value:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary.serialize_json(
                value["ExternalIdpConfidentialAuthCode"]
            )
        }
    else:
        raise SerializationError(
            "IdpAuthorizingConfigurationSummaryDetail: no variant present"
        )


def deserialize_json(data: dict) -> IdpAuthorizingConfigurationSummaryDetail:
    if data.get("ExternalIdpPublicAuthCode") is not None:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config.deserialize_json(
                data["ExternalIdpPublicAuthCode"]
            )
        }
    elif data.get("ExternalIdpConfidentialAuthCode") is not None:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary.deserialize_json(
                data["ExternalIdpConfidentialAuthCode"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "IdpAuthorizingConfigurationSummaryDetail: no recognized variant key"
        )
