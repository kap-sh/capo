"""Generated from Smithy shape ``com.amazonaws.securitylake#DeleteAwsLogSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.account_list


class DeleteAwsLogSourceResponse(TypedDict, closed=True):
    failed: NotRequired["capo_securitylake.types.account_list.AccountList"]
    """<p>Deletion of the Amazon Web Services sources failed as the account is not a part of the organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteAwsLogSourceResponse:
    out: DeleteAwsLogSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("failed") is not None:
        import capo_securitylake.types.account_list

        out["failed"] = capo_securitylake.types.account_list._deserialize_json(
            data["failed"]
        )
    return out
