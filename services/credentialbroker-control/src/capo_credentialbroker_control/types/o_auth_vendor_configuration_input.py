"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OAuthVendorConfigurationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.atlassian_o_auth_configuration_input
    import capo_credentialbroker_control.types.cognito_o_auth_configuration_input
    import capo_credentialbroker_control.types.custom_o_auth_configuration_input
    import capo_credentialbroker_control.types.github_o_auth_configuration_input
    import capo_credentialbroker_control.types.google_o_auth_configuration_input
    import capo_credentialbroker_control.types.linkedin_o_auth_configuration_input
    import capo_credentialbroker_control.types.microsoft_o_auth_configuration_input
    import capo_credentialbroker_control.types.okta_o_auth_configuration_input
    import capo_credentialbroker_control.types.salesforce_o_auth_configuration_input
    import capo_credentialbroker_control.types.slack_o_auth_configuration_input


class OAuthVendorConfigurationInputGithubConfigurationMember(TypedDict, closed=True):
    githubConfiguration: "capo_credentialbroker_control.types.github_o_auth_configuration_input.GithubOAuthConfigurationInput"


class OAuthVendorConfigurationInputGoogleConfigurationMember(TypedDict, closed=True):
    googleConfiguration: "capo_credentialbroker_control.types.google_o_auth_configuration_input.GoogleOAuthConfigurationInput"


class OAuthVendorConfigurationInputCognitoConfigurationMember(TypedDict, closed=True):
    cognitoConfiguration: "capo_credentialbroker_control.types.cognito_o_auth_configuration_input.CognitoOAuthConfigurationInput"


class OAuthVendorConfigurationInputMicrosoftConfigurationMember(TypedDict, closed=True):
    microsoftConfiguration: "capo_credentialbroker_control.types.microsoft_o_auth_configuration_input.MicrosoftOAuthConfigurationInput"


class OAuthVendorConfigurationInputAtlassianConfigurationMember(TypedDict, closed=True):
    atlassianConfiguration: "capo_credentialbroker_control.types.atlassian_o_auth_configuration_input.AtlassianOAuthConfigurationInput"


class OAuthVendorConfigurationInputOktaConfigurationMember(TypedDict, closed=True):
    oktaConfiguration: "capo_credentialbroker_control.types.okta_o_auth_configuration_input.OktaOAuthConfigurationInput"


class OAuthVendorConfigurationInputSlackConfigurationMember(TypedDict, closed=True):
    slackConfiguration: "capo_credentialbroker_control.types.slack_o_auth_configuration_input.SlackOAuthConfigurationInput"


class OAuthVendorConfigurationInputSalesforceConfigurationMember(
    TypedDict, closed=True
):
    salesforceConfiguration: "capo_credentialbroker_control.types.salesforce_o_auth_configuration_input.SalesforceOAuthConfigurationInput"


class OAuthVendorConfigurationInputLinkedinConfigurationMember(TypedDict, closed=True):
    linkedinConfiguration: "capo_credentialbroker_control.types.linkedin_o_auth_configuration_input.LinkedinOAuthConfigurationInput"


class OAuthVendorConfigurationInputCustomConfigurationMember(TypedDict, closed=True):
    customConfiguration: "capo_credentialbroker_control.types.custom_o_auth_configuration_input.CustomOAuthConfigurationInput"


OAuthVendorConfigurationInput: TypeAlias = (
    OAuthVendorConfigurationInputGithubConfigurationMember
    | OAuthVendorConfigurationInputGoogleConfigurationMember
    | OAuthVendorConfigurationInputCognitoConfigurationMember
    | OAuthVendorConfigurationInputMicrosoftConfigurationMember
    | OAuthVendorConfigurationInputAtlassianConfigurationMember
    | OAuthVendorConfigurationInputOktaConfigurationMember
    | OAuthVendorConfigurationInputSlackConfigurationMember
    | OAuthVendorConfigurationInputSalesforceConfigurationMember
    | OAuthVendorConfigurationInputLinkedinConfigurationMember
    | OAuthVendorConfigurationInputCustomConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: OAuthVendorConfigurationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OAuthVendorConfigurationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "githubConfiguration" in value:
        import capo_credentialbroker_control.types.github_o_auth_configuration_input

        return {
            "githubConfiguration": capo_credentialbroker_control.types.github_o_auth_configuration_input.serialize_json(
                value["githubConfiguration"]
            )
        }
    elif "googleConfiguration" in value:
        import capo_credentialbroker_control.types.google_o_auth_configuration_input

        return {
            "googleConfiguration": capo_credentialbroker_control.types.google_o_auth_configuration_input.serialize_json(
                value["googleConfiguration"]
            )
        }
    elif "cognitoConfiguration" in value:
        import capo_credentialbroker_control.types.cognito_o_auth_configuration_input

        return {
            "cognitoConfiguration": capo_credentialbroker_control.types.cognito_o_auth_configuration_input.serialize_json(
                value["cognitoConfiguration"]
            )
        }
    elif "microsoftConfiguration" in value:
        import capo_credentialbroker_control.types.microsoft_o_auth_configuration_input

        return {
            "microsoftConfiguration": capo_credentialbroker_control.types.microsoft_o_auth_configuration_input.serialize_json(
                value["microsoftConfiguration"]
            )
        }
    elif "atlassianConfiguration" in value:
        import capo_credentialbroker_control.types.atlassian_o_auth_configuration_input

        return {
            "atlassianConfiguration": capo_credentialbroker_control.types.atlassian_o_auth_configuration_input.serialize_json(
                value["atlassianConfiguration"]
            )
        }
    elif "oktaConfiguration" in value:
        import capo_credentialbroker_control.types.okta_o_auth_configuration_input

        return {
            "oktaConfiguration": capo_credentialbroker_control.types.okta_o_auth_configuration_input.serialize_json(
                value["oktaConfiguration"]
            )
        }
    elif "slackConfiguration" in value:
        import capo_credentialbroker_control.types.slack_o_auth_configuration_input

        return {
            "slackConfiguration": capo_credentialbroker_control.types.slack_o_auth_configuration_input.serialize_json(
                value["slackConfiguration"]
            )
        }
    elif "salesforceConfiguration" in value:
        import capo_credentialbroker_control.types.salesforce_o_auth_configuration_input

        return {
            "salesforceConfiguration": capo_credentialbroker_control.types.salesforce_o_auth_configuration_input.serialize_json(
                value["salesforceConfiguration"]
            )
        }
    elif "linkedinConfiguration" in value:
        import capo_credentialbroker_control.types.linkedin_o_auth_configuration_input

        return {
            "linkedinConfiguration": capo_credentialbroker_control.types.linkedin_o_auth_configuration_input.serialize_json(
                value["linkedinConfiguration"]
            )
        }
    elif "customConfiguration" in value:
        import capo_credentialbroker_control.types.custom_o_auth_configuration_input

        return {
            "customConfiguration": capo_credentialbroker_control.types.custom_o_auth_configuration_input.serialize_json(
                value["customConfiguration"]
            )
        }
    else:
        raise SerializationError("OAuthVendorConfigurationInput: no variant present")


def deserialize_json(data: dict) -> OAuthVendorConfigurationInput:
    if data.get("githubConfiguration") is not None:
        import capo_credentialbroker_control.types.github_o_auth_configuration_input

        return {
            "githubConfiguration": capo_credentialbroker_control.types.github_o_auth_configuration_input.deserialize_json(
                data["githubConfiguration"]
            )
        }
    elif data.get("googleConfiguration") is not None:
        import capo_credentialbroker_control.types.google_o_auth_configuration_input

        return {
            "googleConfiguration": capo_credentialbroker_control.types.google_o_auth_configuration_input.deserialize_json(
                data["googleConfiguration"]
            )
        }
    elif data.get("cognitoConfiguration") is not None:
        import capo_credentialbroker_control.types.cognito_o_auth_configuration_input

        return {
            "cognitoConfiguration": capo_credentialbroker_control.types.cognito_o_auth_configuration_input.deserialize_json(
                data["cognitoConfiguration"]
            )
        }
    elif data.get("microsoftConfiguration") is not None:
        import capo_credentialbroker_control.types.microsoft_o_auth_configuration_input

        return {
            "microsoftConfiguration": capo_credentialbroker_control.types.microsoft_o_auth_configuration_input.deserialize_json(
                data["microsoftConfiguration"]
            )
        }
    elif data.get("atlassianConfiguration") is not None:
        import capo_credentialbroker_control.types.atlassian_o_auth_configuration_input

        return {
            "atlassianConfiguration": capo_credentialbroker_control.types.atlassian_o_auth_configuration_input.deserialize_json(
                data["atlassianConfiguration"]
            )
        }
    elif data.get("oktaConfiguration") is not None:
        import capo_credentialbroker_control.types.okta_o_auth_configuration_input

        return {
            "oktaConfiguration": capo_credentialbroker_control.types.okta_o_auth_configuration_input.deserialize_json(
                data["oktaConfiguration"]
            )
        }
    elif data.get("slackConfiguration") is not None:
        import capo_credentialbroker_control.types.slack_o_auth_configuration_input

        return {
            "slackConfiguration": capo_credentialbroker_control.types.slack_o_auth_configuration_input.deserialize_json(
                data["slackConfiguration"]
            )
        }
    elif data.get("salesforceConfiguration") is not None:
        import capo_credentialbroker_control.types.salesforce_o_auth_configuration_input

        return {
            "salesforceConfiguration": capo_credentialbroker_control.types.salesforce_o_auth_configuration_input.deserialize_json(
                data["salesforceConfiguration"]
            )
        }
    elif data.get("linkedinConfiguration") is not None:
        import capo_credentialbroker_control.types.linkedin_o_auth_configuration_input

        return {
            "linkedinConfiguration": capo_credentialbroker_control.types.linkedin_o_auth_configuration_input.deserialize_json(
                data["linkedinConfiguration"]
            )
        }
    elif data.get("customConfiguration") is not None:
        import capo_credentialbroker_control.types.custom_o_auth_configuration_input

        return {
            "customConfiguration": capo_credentialbroker_control.types.custom_o_auth_configuration_input.deserialize_json(
                data["customConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "OAuthVendorConfigurationInput: no recognized variant key"
        )


def redact_sensitive(value: OAuthVendorConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "githubConfiguration" in value:
        import capo_credentialbroker_control.types.github_o_auth_configuration_input

        out["githubConfiguration"] = (
            capo_credentialbroker_control.types.github_o_auth_configuration_input.redact_sensitive(
                value["githubConfiguration"]
            )
        )
    if "googleConfiguration" in value:
        import capo_credentialbroker_control.types.google_o_auth_configuration_input

        out["googleConfiguration"] = (
            capo_credentialbroker_control.types.google_o_auth_configuration_input.redact_sensitive(
                value["googleConfiguration"]
            )
        )
    if "cognitoConfiguration" in value:
        import capo_credentialbroker_control.types.cognito_o_auth_configuration_input

        out["cognitoConfiguration"] = (
            capo_credentialbroker_control.types.cognito_o_auth_configuration_input.redact_sensitive(
                value["cognitoConfiguration"]
            )
        )
    if "microsoftConfiguration" in value:
        import capo_credentialbroker_control.types.microsoft_o_auth_configuration_input

        out["microsoftConfiguration"] = (
            capo_credentialbroker_control.types.microsoft_o_auth_configuration_input.redact_sensitive(
                value["microsoftConfiguration"]
            )
        )
    if "atlassianConfiguration" in value:
        import capo_credentialbroker_control.types.atlassian_o_auth_configuration_input

        out["atlassianConfiguration"] = (
            capo_credentialbroker_control.types.atlassian_o_auth_configuration_input.redact_sensitive(
                value["atlassianConfiguration"]
            )
        )
    if "oktaConfiguration" in value:
        import capo_credentialbroker_control.types.okta_o_auth_configuration_input

        out["oktaConfiguration"] = (
            capo_credentialbroker_control.types.okta_o_auth_configuration_input.redact_sensitive(
                value["oktaConfiguration"]
            )
        )
    if "slackConfiguration" in value:
        import capo_credentialbroker_control.types.slack_o_auth_configuration_input

        out["slackConfiguration"] = (
            capo_credentialbroker_control.types.slack_o_auth_configuration_input.redact_sensitive(
                value["slackConfiguration"]
            )
        )
    if "salesforceConfiguration" in value:
        import capo_credentialbroker_control.types.salesforce_o_auth_configuration_input

        out["salesforceConfiguration"] = (
            capo_credentialbroker_control.types.salesforce_o_auth_configuration_input.redact_sensitive(
                value["salesforceConfiguration"]
            )
        )
    if "linkedinConfiguration" in value:
        import capo_credentialbroker_control.types.linkedin_o_auth_configuration_input

        out["linkedinConfiguration"] = (
            capo_credentialbroker_control.types.linkedin_o_auth_configuration_input.redact_sensitive(
                value["linkedinConfiguration"]
            )
        )
    if "customConfiguration" in value:
        import capo_credentialbroker_control.types.custom_o_auth_configuration_input

        out["customConfiguration"] = (
            capo_credentialbroker_control.types.custom_o_auth_configuration_input.redact_sensitive(
                value["customConfiguration"]
            )
        )
    return out
