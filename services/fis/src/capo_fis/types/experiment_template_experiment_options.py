"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateExperimentOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.account_targeting
    import capo_fis.types.empty_target_resolution_mode


class ExperimentTemplateExperimentOptions(TypedDict, closed=True):
    account_targeting: NotRequired["capo_fis.types.account_targeting.AccountTargeting"]
    """<p>The account targeting setting for an experiment template. </p>"""
    empty_target_resolution_mode: NotRequired[
        "capo_fis.types.empty_target_resolution_mode.EmptyTargetResolutionMode"
    ]
    """<p>The empty target resolution mode for an experiment template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateExperimentOptions:
    out: ExperimentTemplateExperimentOptions = {}  # type: ignore[typeddict-item]
    if data.get("accountTargeting") is not None:
        import capo_fis.types.account_targeting

        out["account_targeting"] = capo_fis.types.account_targeting._deserialize_json(
            data["accountTargeting"]
        )
    if data.get("emptyTargetResolutionMode") is not None:
        import capo_fis.types.empty_target_resolution_mode

        out["empty_target_resolution_mode"] = (
            capo_fis.types.empty_target_resolution_mode._deserialize_json(
                data["emptyTargetResolutionMode"]
            )
        )
    return out
