"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAccessControlApplicationSecretRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_description
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.client_secret_configuration
    import capo_quicksight.types.short_restrictive_resource_id


class CreateAccessControlApplicationSecretRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the access control application.</p>"""
    description: NotRequired[
        "capo_quicksight.types.access_control_application_description.AccessControlApplicationDescription"
    ]
    """<p>A description of the client secret, for example <code>rotation-june-2026</code>. If you don't provide a description, the client secret has no description.</p>"""
    client_secret_configuration: (
        "capo_quicksight.types.client_secret_configuration.ClientSecretConfiguration"
    )
    """<p>The source of the client secret, which is your IdP, and the Amazon Web Services Secrets Manager ARNs of the secret.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAccessControlApplicationSecretRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    import capo_quicksight.types.client_secret_configuration

    out["ClientSecretConfiguration"] = (
        capo_quicksight.types.client_secret_configuration.serialize_json(
            value["client_secret_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> CreateAccessControlApplicationSecretRequest:
    out: CreateAccessControlApplicationSecretRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ClientSecretConfiguration") is not None:
        import capo_quicksight.types.client_secret_configuration

        out["client_secret_configuration"] = (
            capo_quicksight.types.client_secret_configuration.deserialize_json(
                data["ClientSecretConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateAccessControlApplicationSecretRequest.client_secret_configuration required"
        )
    return out
