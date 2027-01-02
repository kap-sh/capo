"""Generated from Smithy shape ``com.amazonaws.organizations#CloseAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.account_id


class CloseAccountRequest(TypedDict, closed=True):
    account_id: "capo_organizations.types.account_id.AccountId"
    """<p>Retrieves the Amazon Web Services account Id for the current <code>CloseAccount</code> API request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloseAccountRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    return out
