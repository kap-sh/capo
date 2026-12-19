"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AmazonPayConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.amazon_pay_environment_type
    import capo_bedrock_agentcore_control.types.amazon_pay_merchant_id_type
    import capo_bedrock_agentcore_control.types.amazon_pay_region_type
    import capo_bedrock_agentcore_control.types.amazon_pay_store_id_type
    import capo_bedrock_agentcore_control.types.default_amazon_pay_authorization_token_type
    import capo_bedrock_agentcore_control.types.secret_reference
    import capo_bedrock_agentcore_control.types.secret_source_type


class AmazonPayConfigurationInput(TypedDict, closed=True):
    merchant_id: "capo_bedrock_agentcore_control.types.amazon_pay_merchant_id_type.AmazonPayMerchantIdType"
    """<p>The Amazon Pay merchant ID (Seller ID) of the merchant account.</p>"""
    store_id: "capo_bedrock_agentcore_control.types.amazon_pay_store_id_type.AmazonPayStoreIdType"
    """<p>The Amazon Pay client store ID of the merchant's store.</p>"""
    authorization_token: "capo_bedrock_agentcore_control.types.default_amazon_pay_authorization_token_type.DefaultAmazonPayAuthorizationTokenType"
    """<p>The authorization token, provided inline: either the MWS authorization token from the Seller Central grant or a delegated authorization token. AgentCore stores it for you. Mutually exclusive with <code>authorizationTokenConfig</code>.</p>"""
    authorization_token_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """<p>Where the authorization token is stored. If you provide <code>authorizationToken</code> and omit this field, <code>MANAGED</code> is used.</p> <ul> <li> <p> <code>MANAGED</code> - AgentCore stores the authorization token that you provide in <code>authorizationToken</code>.</p> </li> <li> <p> <code>EXTERNAL</code> - The authorization token is in your own Amazon Web Services Secrets Manager secret, referenced by <code>authorizationTokenConfig</code>.</p> </li> </ul>"""
    authorization_token_config: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_reference.SecretReference"
    ]
    """Reference to your Secrets Manager secret that holds the authorization token (EXTERNAL). Mutually exclusive with authorizationToken."""
    environment: "capo_bedrock_agentcore_control.types.amazon_pay_environment_type.AmazonPayEnvironmentType"
    """<p>The Amazon Pay environment of the merchant account.</p> <ul> <li> <p> <code>LIVE</code> - The Amazon Pay production environment.</p> </li> <li> <p> <code>SANDBOX</code> - The Amazon Pay sandbox environment, for testing.</p> </li> </ul>"""
    amazon_pay_region: "capo_bedrock_agentcore_control.types.amazon_pay_region_type.AmazonPayRegionType"
    """<p>The Amazon Pay region that the merchant's authorization token belongs to. AgentCore uses it to select the Amazon Pay API endpoint.</p> <ul> <li> <p> <code>NA</code> - North America.</p> </li> <li> <p> <code>EU</code> - Europe.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: AmazonPayConfigurationInput) -> dict:
    out: dict = {}
    out["merchantId"] = value["merchant_id"]
    out["storeId"] = value["store_id"]
    out["authorizationToken"] = value.get("authorization_token", "")
    if "authorization_token_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["authorizationTokenSource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["authorization_token_source"]
            )
        )
    if "authorization_token_config" in value:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["authorizationTokenConfig"] = (
            capo_bedrock_agentcore_control.types.secret_reference.serialize_json(
                value["authorization_token_config"]
            )
        )
    import capo_bedrock_agentcore_control.types.amazon_pay_environment_type

    out["environment"] = (
        capo_bedrock_agentcore_control.types.amazon_pay_environment_type.serialize_json(
            value["environment"]
        )
    )
    import capo_bedrock_agentcore_control.types.amazon_pay_region_type

    out["amazonPayRegion"] = (
        capo_bedrock_agentcore_control.types.amazon_pay_region_type.serialize_json(
            value["amazon_pay_region"]
        )
    )
    return out


def deserialize_json(data: dict) -> AmazonPayConfigurationInput:
    out: AmazonPayConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("merchantId") is not None:
        out["merchant_id"] = data["merchantId"]
    else:
        out["merchant_id"] = ""
    if data.get("storeId") is not None:
        out["store_id"] = data["storeId"]
    else:
        out["store_id"] = ""
    if data.get("authorizationToken") is not None:
        out["authorization_token"] = data["authorizationToken"]
    else:
        out["authorization_token"] = ""
    if data.get("authorizationTokenSource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["authorization_token_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["authorizationTokenSource"]
            )
        )
    if data.get("authorizationTokenConfig") is not None:
        import capo_bedrock_agentcore_control.types.secret_reference

        out["authorization_token_config"] = (
            capo_bedrock_agentcore_control.types.secret_reference.deserialize_json(
                data["authorizationTokenConfig"]
            )
        )
    if data.get("environment") is not None:
        import capo_bedrock_agentcore_control.types.amazon_pay_environment_type

        out["environment"] = (
            capo_bedrock_agentcore_control.types.amazon_pay_environment_type.deserialize_json(
                data["environment"]
            )
        )
    else:
        import typing

        out["environment"] = typing.cast(
            "capo_bedrock_agentcore_control.types.amazon_pay_environment_type.AmazonPayEnvironmentType",
            "",
        )
    if data.get("amazonPayRegion") is not None:
        import capo_bedrock_agentcore_control.types.amazon_pay_region_type

        out["amazon_pay_region"] = (
            capo_bedrock_agentcore_control.types.amazon_pay_region_type.deserialize_json(
                data["amazonPayRegion"]
            )
        )
    else:
        import typing

        out["amazon_pay_region"] = typing.cast(
            "capo_bedrock_agentcore_control.types.amazon_pay_region_type.AmazonPayRegionType",
            "",
        )
    return out


def redact_sensitive(value: AmazonPayConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_token" in value:
        out["authorization_token"] = "*** Sensitive Data Redacted ***"
    return out
