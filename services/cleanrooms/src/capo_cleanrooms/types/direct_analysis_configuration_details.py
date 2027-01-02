"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DirectAnalysisConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.receiver_account_ids


class DirectAnalysisConfigurationDetails(TypedDict, closed=True):
    receiver_account_ids: NotRequired[
        "capo_cleanrooms.types.receiver_account_ids.ReceiverAccountIds"
    ]
    """<p> The account IDs for the member who received the results of a protected query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DirectAnalysisConfigurationDetails:
    out: DirectAnalysisConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("receiverAccountIds") is not None:
        import capo_cleanrooms.types.receiver_account_ids

        out["receiver_account_ids"] = (
            capo_cleanrooms.types.receiver_account_ids._deserialize_json(
                data["receiverAccountIds"]
            )
        )
    return out
