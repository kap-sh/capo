"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EmbeddedCryptoWallet``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.crypto_wallet_network
    import capo_bedrock_agentcore.types.linked_account_list


class EmbeddedCryptoWallet(TypedDict, closed=True):
    network: "capo_bedrock_agentcore.types.crypto_wallet_network.CryptoWalletNetwork"
    """<p>The blockchain network for this embedded crypto wallet. Supported networks: ETHEREUM, SOLANA.</p>"""
    linked_accounts: (
        "capo_bedrock_agentcore.types.linked_account_list.LinkedAccountList"
    )
    """<p>List of linked accounts linked to this wallet. Each represents a way the end user can authenticate to this wallet.</p>"""
    wallet_address: NotRequired["str"]
    """<p>The wallet address on the specified blockchain network.</p>"""
    redirect_url: NotRequired["str"]
    """<p>URL for the end user to complete a provider-specific action such as wallet linking or onboarding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EmbeddedCryptoWallet) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.crypto_wallet_network

    out["network"] = capo_bedrock_agentcore.types.crypto_wallet_network._serialize_json(
        value["network"]
    )
    import capo_bedrock_agentcore.types.linked_account_list

    out["linkedAccounts"] = (
        capo_bedrock_agentcore.types.linked_account_list._serialize_json(
            value["linked_accounts"]
        )
    )
    if "wallet_address" in value:
        out["walletAddress"] = value["wallet_address"]
    if "redirect_url" in value:
        out["redirectUrl"] = value["redirect_url"]
    return out


def _deserialize_json(data: dict) -> EmbeddedCryptoWallet:
    out: EmbeddedCryptoWallet = {}  # type: ignore[typeddict-item]
    if data.get("network") is not None:
        import capo_bedrock_agentcore.types.crypto_wallet_network

        out["network"] = (
            capo_bedrock_agentcore.types.crypto_wallet_network._deserialize_json(
                data["network"]
            )
        )
    else:
        import typing

        out["network"] = typing.cast(
            "capo_bedrock_agentcore.types.crypto_wallet_network.CryptoWalletNetwork", ""
        )
    if data.get("linkedAccounts") is not None:
        import capo_bedrock_agentcore.types.linked_account_list

        out["linked_accounts"] = (
            capo_bedrock_agentcore.types.linked_account_list._deserialize_json(
                data["linkedAccounts"]
            )
        )
    else:
        out["linked_accounts"] = []
    if data.get("walletAddress") is not None:
        out["wallet_address"] = data["walletAddress"]
    if data.get("redirectUrl") is not None:
        out["redirect_url"] = data["redirectUrl"]
    return out


def _redact_sensitive(value: EmbeddedCryptoWallet) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "linked_accounts" in value:
        import capo_bedrock_agentcore.types.linked_account_list

        out["linked_accounts"] = (
            capo_bedrock_agentcore.types.linked_account_list._redact_sensitive(
                value["linked_accounts"]
            )
        )
    return out
