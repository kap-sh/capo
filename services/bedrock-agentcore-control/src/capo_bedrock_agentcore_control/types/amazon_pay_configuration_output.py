"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AmazonPayConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agentcore_control.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.amazon_pay_environment_type
    import capo_bedrock_agentcore_control.types.amazon_pay_merchant_id_type
    import capo_bedrock_agentcore_control.types.amazon_pay_region_type
    import capo_bedrock_agentcore_control.types.amazon_pay_store_id_type
    import capo_bedrock_agentcore_control.types.secret
    import capo_bedrock_agentcore_control.types.secret_json_key_type
    import capo_bedrock_agentcore_control.types.secret_source_type


class AmazonPayConfigurationOutput(TypedDict, closed=True):
    merchant_id: "capo_bedrock_agentcore_control.types.amazon_pay_merchant_id_type.AmazonPayMerchantIdType"
    """Amazon Pay merchant ID (Seller ID) of the merchant account."""
    store_id: "capo_bedrock_agentcore_control.types.amazon_pay_store_id_type.AmazonPayStoreIdType"
    """Amazon Pay client store ID of the merchant's store."""
    authorization_token_arn: "capo_bedrock_agentcore_control.types.secret.Secret"
    """ARN of the secret that holds the authorization token."""
    authorization_token_json_key: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_json_key_type.SecretJsonKeyType"
    ]
    """JSON key of the authorization token inside the secret value, for an EXTERNAL secret."""
    authorization_token_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """Where the authorization token is stored: MANAGED by AgentCore or EXTERNAL in your Secrets Manager secret."""
    environment: "capo_bedrock_agentcore_control.types.amazon_pay_environment_type.AmazonPayEnvironmentType"
    """Amazon Pay environment: LIVE or SANDBOX."""
    amazon_pay_region: NotRequired[
        "capo_bedrock_agentcore_control.types.amazon_pay_region_type.AmazonPayRegionType"
    ]
    """The Amazon Pay region the merchant's authorization token belongs to (NA or EU)."""


# --- restJson1 ser/de ---
def serialize_json(value: AmazonPayConfigurationOutput) -> dict:
    out: dict = {}
    out["merchantId"] = value["merchant_id"]
    out["storeId"] = value["store_id"]
    import capo_bedrock_agentcore_control.types.secret

    out["authorizationTokenArn"] = (
        capo_bedrock_agentcore_control.types.secret.serialize_json(
            value["authorization_token_arn"]
        )
    )
    if "authorization_token_json_key" in value:
        out["authorizationTokenJsonKey"] = value["authorization_token_json_key"]
    if "authorization_token_source" in value:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["authorizationTokenSource"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.serialize_json(
                value["authorization_token_source"]
            )
        )
    import capo_bedrock_agentcore_control.types.amazon_pay_environment_type

    out["environment"] = (
        capo_bedrock_agentcore_control.types.amazon_pay_environment_type.serialize_json(
            value["environment"]
        )
    )
    if "amazon_pay_region" in value:
        import capo_bedrock_agentcore_control.types.amazon_pay_region_type

        out["amazonPayRegion"] = (
            capo_bedrock_agentcore_control.types.amazon_pay_region_type.serialize_json(
                value["amazon_pay_region"]
            )
        )
    return out


def deserialize_json(data: dict) -> AmazonPayConfigurationOutput:
    out: AmazonPayConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("merchantId") is not None:
        out["merchant_id"] = data["merchantId"]
    else:
        out["merchant_id"] = ""
    if data.get("storeId") is not None:
        out["store_id"] = data["storeId"]
    else:
        out["store_id"] = ""
    if data.get("authorizationTokenArn") is not None:
        import capo_bedrock_agentcore_control.types.secret

        out["authorization_token_arn"] = (
            capo_bedrock_agentcore_control.types.secret.deserialize_json(
                data["authorizationTokenArn"]
            )
        )
    else:
        raise DeserializationError(
            "AmazonPayConfigurationOutput.authorization_token_arn required"
        )
    if data.get("authorizationTokenJsonKey") is not None:
        out["authorization_token_json_key"] = data["authorizationTokenJsonKey"]
    if data.get("authorizationTokenSource") is not None:
        import capo_bedrock_agentcore_control.types.secret_source_type

        out["authorization_token_source"] = (
            capo_bedrock_agentcore_control.types.secret_source_type.deserialize_json(
                data["authorizationTokenSource"]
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
    return out
