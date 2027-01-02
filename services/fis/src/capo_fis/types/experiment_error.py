"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_error_account_id
    import capo_fis.types.experiment_error_code
    import capo_fis.types.experiment_error_location


class ExperimentError(TypedDict, closed=True):
    account_id: NotRequired[
        "capo_fis.types.experiment_error_account_id.ExperimentErrorAccountId"
    ]
    """<p>The Amazon Web Services Account ID where the experiment failure occurred.</p>"""
    code: NotRequired["capo_fis.types.experiment_error_code.ExperimentErrorCode"]
    """<p>The error code for the failed experiment.</p>"""
    location: NotRequired[
        "capo_fis.types.experiment_error_location.ExperimentErrorLocation"
    ]
    """<p>Context for the section of the experiment template that failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentError:
    out: ExperimentError = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("location") is not None:
        out["location"] = data["location"]
    return out
