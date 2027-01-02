"""Generated from Smithy shape ``com.amazonaws.supportapp#GetAccountAliasResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support_app.types.aws_account_alias


class GetAccountAliasResult(TypedDict, closed=True):
    account_alias: NotRequired[
        "capo_support_app.types.aws_account_alias.awsAccountAlias"
    ]
    """<p>An alias or short name for an Amazon Web Services account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccountAliasResult:
    out: GetAccountAliasResult = {}  # type: ignore[typeddict-item]
    if data.get("accountAlias") is not None:
        out["account_alias"] = data["accountAlias"]
    return out
