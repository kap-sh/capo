"""Generated from Smithy shape ``com.amazonaws.quicksight#IdpAuthorizingConfigurationSummaryDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError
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
def _deserialize_json(data: dict) -> IdpAuthorizingConfigurationSummaryDetail:
    if data.get("ExternalIdpPublicAuthCode") is not None:
        import capo_quicksight.types.external_idp_public_auth_code_authorizing_config

        return {
            "ExternalIdpPublicAuthCode": capo_quicksight.types.external_idp_public_auth_code_authorizing_config._deserialize_json(
                data["ExternalIdpPublicAuthCode"]
            )
        }
    elif data.get("ExternalIdpConfidentialAuthCode") is not None:
        import capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary

        return {
            "ExternalIdpConfidentialAuthCode": capo_quicksight.types.external_idp_confidential_auth_code_authorizing_config_summary._deserialize_json(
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
