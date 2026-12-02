"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#OAuthVendorConfigurationOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_credentialbroker_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_credentialbroker_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.atlassian_o_auth_configuration_output
    import capo_credentialbroker_control.types.cognito_o_auth_configuration_output
    import capo_credentialbroker_control.types.custom_o_auth_configuration_output
    import capo_credentialbroker_control.types.github_o_auth_configuration_output
    import capo_credentialbroker_control.types.google_o_auth_configuration_output
    import capo_credentialbroker_control.types.linkedin_o_auth_configuration_output
    import capo_credentialbroker_control.types.microsoft_o_auth_configuration_output
    import capo_credentialbroker_control.types.okta_o_auth_configuration_output
    import capo_credentialbroker_control.types.salesforce_o_auth_configuration_output
    import capo_credentialbroker_control.types.slack_o_auth_configuration_output


class OAuthVendorConfigurationOutputGithubConfigurationMember(TypedDict, closed=True):
    githubConfiguration: "capo_credentialbroker_control.types.github_o_auth_configuration_output.GithubOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputGoogleConfigurationMember(TypedDict, closed=True):
    googleConfiguration: "capo_credentialbroker_control.types.google_o_auth_configuration_output.GoogleOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputCognitoConfigurationMember(TypedDict, closed=True):
    cognitoConfiguration: "capo_credentialbroker_control.types.cognito_o_auth_configuration_output.CognitoOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputMicrosoftConfigurationMember(
    TypedDict, closed=True
):
    microsoftConfiguration: "capo_credentialbroker_control.types.microsoft_o_auth_configuration_output.MicrosoftOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputAtlassianConfigurationMember(
    TypedDict, closed=True
):
    atlassianConfiguration: "capo_credentialbroker_control.types.atlassian_o_auth_configuration_output.AtlassianOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputOktaConfigurationMember(TypedDict, closed=True):
    oktaConfiguration: "capo_credentialbroker_control.types.okta_o_auth_configuration_output.OktaOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputSlackConfigurationMember(TypedDict, closed=True):
    slackConfiguration: "capo_credentialbroker_control.types.slack_o_auth_configuration_output.SlackOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputSalesforceConfigurationMember(
    TypedDict, closed=True
):
    salesforceConfiguration: "capo_credentialbroker_control.types.salesforce_o_auth_configuration_output.SalesforceOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputLinkedinConfigurationMember(TypedDict, closed=True):
    linkedinConfiguration: "capo_credentialbroker_control.types.linkedin_o_auth_configuration_output.LinkedinOAuthConfigurationOutput"


class OAuthVendorConfigurationOutputCustomConfigurationMember(TypedDict, closed=True):
    customConfiguration: "capo_credentialbroker_control.types.custom_o_auth_configuration_output.CustomOAuthConfigurationOutput"


OAuthVendorConfigurationOutput: TypeAlias = (
    OAuthVendorConfigurationOutputGithubConfigurationMember
    | OAuthVendorConfigurationOutputGoogleConfigurationMember
    | OAuthVendorConfigurationOutputCognitoConfigurationMember
    | OAuthVendorConfigurationOutputMicrosoftConfigurationMember
    | OAuthVendorConfigurationOutputAtlassianConfigurationMember
    | OAuthVendorConfigurationOutputOktaConfigurationMember
    | OAuthVendorConfigurationOutputSlackConfigurationMember
    | OAuthVendorConfigurationOutputSalesforceConfigurationMember
    | OAuthVendorConfigurationOutputLinkedinConfigurationMember
    | OAuthVendorConfigurationOutputCustomConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: OAuthVendorConfigurationOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OAuthVendorConfigurationOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "githubConfiguration" in value:
        import capo_credentialbroker_control.types.github_o_auth_configuration_output

        return {
            "githubConfiguration": capo_credentialbroker_control.types.github_o_auth_configuration_output.serialize_json(
                value["githubConfiguration"]
            )
        }
    elif "googleConfiguration" in value:
        import capo_credentialbroker_control.types.google_o_auth_configuration_output

        return {
            "googleConfiguration": capo_credentialbroker_control.types.google_o_auth_configuration_output.serialize_json(
                value["googleConfiguration"]
            )
        }
    elif "cognitoConfiguration" in value:
        import capo_credentialbroker_control.types.cognito_o_auth_configuration_output

        return {
            "cognitoConfiguration": capo_credentialbroker_control.types.cognito_o_auth_configuration_output.serialize_json(
                value["cognitoConfiguration"]
            )
        }
    elif "microsoftConfiguration" in value:
        import capo_credentialbroker_control.types.microsoft_o_auth_configuration_output

        return {
            "microsoftConfiguration": capo_credentialbroker_control.types.microsoft_o_auth_configuration_output.serialize_json(
                value["microsoftConfiguration"]
            )
        }
    elif "atlassianConfiguration" in value:
        import capo_credentialbroker_control.types.atlassian_o_auth_configuration_output

        return {
            "atlassianConfiguration": capo_credentialbroker_control.types.atlassian_o_auth_configuration_output.serialize_json(
                value["atlassianConfiguration"]
            )
        }
    elif "oktaConfiguration" in value:
        import capo_credentialbroker_control.types.okta_o_auth_configuration_output

        return {
            "oktaConfiguration": capo_credentialbroker_control.types.okta_o_auth_configuration_output.serialize_json(
                value["oktaConfiguration"]
            )
        }
    elif "slackConfiguration" in value:
        import capo_credentialbroker_control.types.slack_o_auth_configuration_output

        return {
            "slackConfiguration": capo_credentialbroker_control.types.slack_o_auth_configuration_output.serialize_json(
                value["slackConfiguration"]
            )
        }
    elif "salesforceConfiguration" in value:
        import capo_credentialbroker_control.types.salesforce_o_auth_configuration_output

        return {
            "salesforceConfiguration": capo_credentialbroker_control.types.salesforce_o_auth_configuration_output.serialize_json(
                value["salesforceConfiguration"]
            )
        }
    elif "linkedinConfiguration" in value:
        import capo_credentialbroker_control.types.linkedin_o_auth_configuration_output

        return {
            "linkedinConfiguration": capo_credentialbroker_control.types.linkedin_o_auth_configuration_output.serialize_json(
                value["linkedinConfiguration"]
            )
        }
    elif "customConfiguration" in value:
        import capo_credentialbroker_control.types.custom_o_auth_configuration_output

        return {
            "customConfiguration": capo_credentialbroker_control.types.custom_o_auth_configuration_output.serialize_json(
                value["customConfiguration"]
            )
        }
    else:
        raise SerializationError("OAuthVendorConfigurationOutput: no variant present")


def deserialize_json(data: dict) -> OAuthVendorConfigurationOutput:
    if data.get("githubConfiguration") is not None:
        import capo_credentialbroker_control.types.github_o_auth_configuration_output

        return {
            "githubConfiguration": capo_credentialbroker_control.types.github_o_auth_configuration_output.deserialize_json(
                data["githubConfiguration"]
            )
        }
    elif data.get("googleConfiguration") is not None:
        import capo_credentialbroker_control.types.google_o_auth_configuration_output

        return {
            "googleConfiguration": capo_credentialbroker_control.types.google_o_auth_configuration_output.deserialize_json(
                data["googleConfiguration"]
            )
        }
    elif data.get("cognitoConfiguration") is not None:
        import capo_credentialbroker_control.types.cognito_o_auth_configuration_output

        return {
            "cognitoConfiguration": capo_credentialbroker_control.types.cognito_o_auth_configuration_output.deserialize_json(
                data["cognitoConfiguration"]
            )
        }
    elif data.get("microsoftConfiguration") is not None:
        import capo_credentialbroker_control.types.microsoft_o_auth_configuration_output

        return {
            "microsoftConfiguration": capo_credentialbroker_control.types.microsoft_o_auth_configuration_output.deserialize_json(
                data["microsoftConfiguration"]
            )
        }
    elif data.get("atlassianConfiguration") is not None:
        import capo_credentialbroker_control.types.atlassian_o_auth_configuration_output

        return {
            "atlassianConfiguration": capo_credentialbroker_control.types.atlassian_o_auth_configuration_output.deserialize_json(
                data["atlassianConfiguration"]
            )
        }
    elif data.get("oktaConfiguration") is not None:
        import capo_credentialbroker_control.types.okta_o_auth_configuration_output

        return {
            "oktaConfiguration": capo_credentialbroker_control.types.okta_o_auth_configuration_output.deserialize_json(
                data["oktaConfiguration"]
            )
        }
    elif data.get("slackConfiguration") is not None:
        import capo_credentialbroker_control.types.slack_o_auth_configuration_output

        return {
            "slackConfiguration": capo_credentialbroker_control.types.slack_o_auth_configuration_output.deserialize_json(
                data["slackConfiguration"]
            )
        }
    elif data.get("salesforceConfiguration") is not None:
        import capo_credentialbroker_control.types.salesforce_o_auth_configuration_output

        return {
            "salesforceConfiguration": capo_credentialbroker_control.types.salesforce_o_auth_configuration_output.deserialize_json(
                data["salesforceConfiguration"]
            )
        }
    elif data.get("linkedinConfiguration") is not None:
        import capo_credentialbroker_control.types.linkedin_o_auth_configuration_output

        return {
            "linkedinConfiguration": capo_credentialbroker_control.types.linkedin_o_auth_configuration_output.deserialize_json(
                data["linkedinConfiguration"]
            )
        }
    elif data.get("customConfiguration") is not None:
        import capo_credentialbroker_control.types.custom_o_auth_configuration_output

        return {
            "customConfiguration": capo_credentialbroker_control.types.custom_o_auth_configuration_output.deserialize_json(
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
            "OAuthVendorConfigurationOutput: no recognized variant key"
        )
