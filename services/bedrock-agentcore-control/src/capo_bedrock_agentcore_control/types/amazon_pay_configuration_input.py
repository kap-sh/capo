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
    """Amazon Pay merchant ID (Seller ID) of the merchant account."""
    store_id: "capo_bedrock_agentcore_control.types.amazon_pay_store_id_type.AmazonPayStoreIdType"
    """Amazon Pay client store ID of the merchant's store."""
    authorization_token: "capo_bedrock_agentcore_control.types.default_amazon_pay_authorization_token_type.DefaultAmazonPayAuthorizationTokenType"
    """Inline MWSAuthToken or delegated authorization token (MANAGED). Mutually exclusive with authorizationTokenConfig. AgentCore stores it as given and exchanges an MWSAuthToken at vend."""
    authorization_token_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """Where the authorization token is stored: MANAGED by AgentCore or EXTERNAL in your Secrets Manager secret."""
    authorization_token_config: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_reference.SecretReference"
    ]
    """Reference to your Secrets Manager secret that holds the authorization token (EXTERNAL). Mutually exclusive with authorizationToken."""
    environment: "capo_bedrock_agentcore_control.types.amazon_pay_environment_type.AmazonPayEnvironmentType"
    """Amazon Pay environment: LIVE or SANDBOX."""
    amazon_pay_region: "capo_bedrock_agentcore_control.types.amazon_pay_region_type.AmazonPayRegionType"
    """The Amazon Pay region the merchant's authorization token belongs to (NA or EU). AgentCore uses it to pick the Amazon Pay API host and the x-amz-pay-region value."""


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
