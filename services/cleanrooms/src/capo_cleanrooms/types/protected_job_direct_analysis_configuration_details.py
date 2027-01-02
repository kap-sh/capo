"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobDirectAnalysisConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_receiver_account_ids


class ProtectedJobDirectAnalysisConfigurationDetails(TypedDict, closed=True):
    receiver_account_ids: NotRequired[
        "capo_cleanrooms.types.protected_job_receiver_account_ids.ProtectedJobReceiverAccountIds"
    ]
    """<p> The receiver account IDs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedJobDirectAnalysisConfigurationDetails:
    out: ProtectedJobDirectAnalysisConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("receiverAccountIds") is not None:
        import capo_cleanrooms.types.protected_job_receiver_account_ids

        out["receiver_account_ids"] = (
            capo_cleanrooms.types.protected_job_receiver_account_ids._deserialize_json(
                data["receiverAccountIds"]
            )
        )
    return out
