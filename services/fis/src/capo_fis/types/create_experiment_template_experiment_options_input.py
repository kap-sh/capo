"""Generated from Smithy shape ``com.amazonaws.fis#CreateExperimentTemplateExperimentOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.account_targeting
    import capo_fis.types.empty_target_resolution_mode


class CreateExperimentTemplateExperimentOptionsInput(TypedDict, closed=True):
    account_targeting: NotRequired["capo_fis.types.account_targeting.AccountTargeting"]
    """<p>Specifies the account targeting setting for experiment options.</p>"""
    empty_target_resolution_mode: NotRequired[
        "capo_fis.types.empty_target_resolution_mode.EmptyTargetResolutionMode"
    ]
    """<p>Specifies the empty target resolution mode for experiment options.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateExperimentTemplateExperimentOptionsInput) -> dict:
    out: dict = {}
    if "account_targeting" in value:
        import capo_fis.types.account_targeting

        out["accountTargeting"] = capo_fis.types.account_targeting._serialize_json(
            value["account_targeting"]
        )
    if "empty_target_resolution_mode" in value:
        import capo_fis.types.empty_target_resolution_mode

        out["emptyTargetResolutionMode"] = (
            capo_fis.types.empty_target_resolution_mode._serialize_json(
                value["empty_target_resolution_mode"]
            )
        )
    return out
