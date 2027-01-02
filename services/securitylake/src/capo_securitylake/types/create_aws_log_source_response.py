"""Generated from Smithy shape ``com.amazonaws.securitylake#CreateAwsLogSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.account_list


class CreateAwsLogSourceResponse(TypedDict, closed=True):
    failed: NotRequired["capo_securitylake.types.account_list.AccountList"]
    """<p>Lists all accounts in which enabling a natively supported Amazon Web Services service as a Security Lake source failed. The failure occurred as these accounts are not part of an organization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAwsLogSourceResponse:
    out: CreateAwsLogSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("failed") is not None:
        import capo_securitylake.types.account_list

        out["failed"] = capo_securitylake.types.account_list._deserialize_json(
            data["failed"]
        )
    return out
