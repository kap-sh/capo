"""Generated from Smithy shape ``com.amazonaws.account#GetMpaConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.configuration_request_details
    import capo_account.types.mpa_approval_team_arn
    import capo_account.types.protected_actions_version


class GetMpaConfigurationResponse(TypedDict, closed=True):
    mpa_approval_team_arn: NotRequired[
        "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the multi-party approval team associated with the account. This member is omitted when multi-party approval isn't enabled.</p>"""
    protected_actions_version: NotRequired[
        "capo_account.types.protected_actions_version.ProtectedActionsVersion"
    ]
    """<p>The version of protected actions in effect for the account. This member is omitted when multi-party approval isn't enabled.</p>"""
    configuration_request: NotRequired[
        "capo_account.types.configuration_request_details.ConfigurationRequestDetails"
    ]
    """<p>The pending configuration request, if one exists. Otherwise, the most recent completed configuration request. This member is omitted if the account has never made a configuration request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMpaConfigurationResponse) -> dict:
    out: dict = {}
    if "mpa_approval_team_arn" in value:
        out["MpaApprovalTeamArn"] = value["mpa_approval_team_arn"]
    if "protected_actions_version" in value:
        out["ProtectedActionsVersion"] = value["protected_actions_version"]
    if "configuration_request" in value:
        import capo_account.types.configuration_request_details

        out["ConfigurationRequest"] = (
            capo_account.types.configuration_request_details.serialize_json(
                value["configuration_request"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetMpaConfigurationResponse:
    out: GetMpaConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("MpaApprovalTeamArn") is not None:
        out["mpa_approval_team_arn"] = data["MpaApprovalTeamArn"]
    if data.get("ProtectedActionsVersion") is not None:
        out["protected_actions_version"] = data["ProtectedActionsVersion"]
    if data.get("ConfigurationRequest") is not None:
        import capo_account.types.configuration_request_details

        out["configuration_request"] = (
            capo_account.types.configuration_request_details.deserialize_json(
                data["ConfigurationRequest"]
            )
        )
    return out
