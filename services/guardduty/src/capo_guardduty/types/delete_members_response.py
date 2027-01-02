"""Generated from Smithy shape ``com.amazonaws.guardduty#DeleteMembersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.unprocessed_accounts


class DeleteMembersResponse(TypedDict, closed=True):
    unprocessed_accounts: NotRequired[
        "capo_guardduty.types.unprocessed_accounts.UnprocessedAccounts"
    ]
    """<p>The accounts that could not be processed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteMembersResponse:
    out: DeleteMembersResponse = {}  # type: ignore[typeddict-item]
    if data.get("unprocessedAccounts") is not None:
        import capo_guardduty.types.unprocessed_accounts

        out["unprocessed_accounts"] = (
            capo_guardduty.types.unprocessed_accounts._deserialize_json(
                data["unprocessedAccounts"]
            )
        )
    return out
