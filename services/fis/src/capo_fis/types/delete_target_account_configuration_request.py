"""Generated from Smithy shape ``com.amazonaws.fis#DeleteTargetAccountConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_id
    import capo_fis.types.target_account_id


class DeleteTargetAccountConfigurationRequest(TypedDict, closed=True):
    experiment_template_id: "capo_fis.types.experiment_template_id.ExperimentTemplateId"
    """<p>The ID of the experiment template.</p>"""
    account_id: "capo_fis.types.target_account_id.TargetAccountId"
    """<p>The Amazon Web Services account ID of the target account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTargetAccountConfigurationRequest) -> dict:
    out: dict = {}
    return out
