"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTargetAccountConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.role_arn
    import capo_fis.types.target_account_configuration_description
    import capo_fis.types.target_account_id


class ExperimentTargetAccountConfigurationSummary(TypedDict, closed=True):
    role_arn: NotRequired["capo_fis.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role for the target account.</p>"""
    account_id: NotRequired["capo_fis.types.target_account_id.TargetAccountId"]
    """<p>The Amazon Web Services account ID of the target account.</p>"""
    description: NotRequired[
        "capo_fis.types.target_account_configuration_description.TargetAccountConfigurationDescription"
    ]
    """<p>The description of the target account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTargetAccountConfigurationSummary:
    out: ExperimentTargetAccountConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
