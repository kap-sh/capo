"""Generated from Smithy shape ``com.amazonaws.supportapp#PutAccountAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_support_app.types.aws_account_alias


class PutAccountAliasRequest(TypedDict, closed=True):
    account_alias: "capo_support_app.types.aws_account_alias.awsAccountAlias"
    """<p>An alias or short name for an Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAccountAliasRequest) -> dict:
    out: dict = {}
    out["accountAlias"] = value["account_alias"]
    return out
