"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateAccountSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.account_settings_detail


class UpdateAccountSettingsResponse(TypedDict, closed=True):
    account_settings_detail: NotRequired[
        "capo_opensearchserverless.types.account_settings_detail.AccountSettingsDetail"
    ]
    """<p>OpenSearch Serverless-related settings for the current Amazon Web Services account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateAccountSettingsResponse:
    out: UpdateAccountSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountSettingsDetail") is not None:
        import capo_opensearchserverless.types.account_settings_detail

        out["account_settings_detail"] = (
            capo_opensearchserverless.types.account_settings_detail._deserialize_aws_json_1_0(
                data["accountSettingsDetail"]
            )
        )
    return out
