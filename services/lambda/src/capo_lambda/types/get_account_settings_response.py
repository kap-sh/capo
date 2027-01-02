"""Generated from Smithy shape ``com.amazonaws.lambda#GetAccountSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.account_limit
    import capo_lambda.types.account_usage


class GetAccountSettingsResponse(TypedDict, closed=True):
    account_limit: NotRequired["capo_lambda.types.account_limit.AccountLimit"]
    """<p>Limits that are related to concurrency and code storage.</p>"""
    account_usage: NotRequired["capo_lambda.types.account_usage.AccountUsage"]
    """<p>The number of functions and amount of storage in use.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccountSettingsResponse:
    out: GetAccountSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountLimit") is not None:
        import capo_lambda.types.account_limit

        out["account_limit"] = capo_lambda.types.account_limit._deserialize_json(
            data["AccountLimit"]
        )
    if data.get("AccountUsage") is not None:
        import capo_lambda.types.account_usage

        out["account_usage"] = capo_lambda.types.account_usage._deserialize_json(
            data["AccountUsage"]
        )
    return out
