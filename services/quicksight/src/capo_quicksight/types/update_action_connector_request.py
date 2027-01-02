"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateActionConnectorRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.action_connector_description
    import capo_quicksight.types.action_connector_name
    import capo_quicksight.types.arn
    import capo_quicksight.types.auth_config
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateActionConnectorRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID that contains the action connector to update.</p>"""
    action_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The unique identifier of the action connector to update.</p>"""
    name: "capo_quicksight.types.action_connector_name.ActionConnectorName"
    """<p>The new name for the action connector.</p>"""
    authentication_config: "capo_quicksight.types.auth_config.AuthConfig"
    """<p>The updated authentication configuration for connecting to the external service.</p>"""
    description: NotRequired[
        "capo_quicksight.types.action_connector_description.ActionConnectorDescription"
    ]
    """<p>The updated description of the action connector.</p>"""
    vpc_connection_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The updated ARN of the VPC connection to use for secure connectivity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateActionConnectorRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_quicksight.types.auth_config

    out["AuthenticationConfig"] = capo_quicksight.types.auth_config._serialize_json(
        value["authentication_config"]
    )
    if "description" in value:
        out["Description"] = value["description"]
    if "vpc_connection_arn" in value:
        out["VpcConnectionArn"] = value["vpc_connection_arn"]
    return out


def _redact_sensitive(value: UpdateActionConnectorRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "authentication_config" in value:
        import capo_quicksight.types.auth_config

        out["authentication_config"] = (
            capo_quicksight.types.auth_config._redact_sensitive(
                value["authentication_config"]
            )
        )
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
