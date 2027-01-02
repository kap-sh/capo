"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateQPersonalizationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.personalization_mode


class UpdateQPersonalizationConfigurationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account account that contains the personalization configuration that the user wants to update.</p>"""
    personalization_mode: (
        "capo_quicksight.types.personalization_mode.PersonalizationMode"
    )
    """<p>An option to allow Amazon Quick Sight to customize data stories with user specific metadata, specifically location and job information, in your IAM Identity Center instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQPersonalizationConfigurationRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.personalization_mode

    out["PersonalizationMode"] = (
        capo_quicksight.types.personalization_mode._serialize_json(
            value["personalization_mode"]
        )
    )
    return out
