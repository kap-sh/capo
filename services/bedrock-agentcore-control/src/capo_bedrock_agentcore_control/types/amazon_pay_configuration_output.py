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
    """<p>The Amazon Pay merchant ID (Seller ID) of the merchant account.</p>"""
    store_id: "capo_bedrock_agentcore_control.types.amazon_pay_store_id_type.AmazonPayStoreIdType"
    """<p>The Amazon Pay client store ID of the merchant's store.</p>"""
    authorization_token_arn: "capo_bedrock_agentcore_control.types.secret.Secret"
    """ARN of the secret that holds the authorization token."""
    authorization_token_json_key: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_json_key_type.SecretJsonKeyType"
    ]
    """<p>The key in the secret's JSON value that holds the authorization token. Present only when the secret stores the authorization token under a named key.</p>"""
    authorization_token_source: NotRequired[
        "capo_bedrock_agentcore_control.types.secret_source_type.SecretSourceType"
    ]
    """<p>Where the authorization token is stored.</p> <ul> <li> <p> <code>MANAGED</code> - AgentCore stores the authorization token.</p> </li> <li> <p> <code>EXTERNAL</code> - The authorization token is in your own Amazon Web Services Secrets Manager secret.</p> </li> </ul>"""
    environment: "capo_bedrock_agentcore_control.types.amazon_pay_environment_type.AmazonPayEnvironmentType"
    """<p>The Amazon Pay environment of the merchant account.</p> <ul> <li> <p> <code>LIVE</code> - The Amazon Pay production environment.</p> </li> <li> <p> <code>SANDBOX</code> - The Amazon Pay sandbox environment, for testing.</p> </li> </ul>"""
    amazon_pay_region: NotRequired[
        "capo_bedrock_agentcore_control.types.amazon_pay_region_type.AmazonPayRegionType"
    ]
    """<p>The Amazon Pay region that the merchant's authorization token belongs to.</p> <ul> <li> <p> <code>NA</code> - North America.</p> </li> <li> <p> <code>EU</code> - Europe.</p> </li> </ul>"""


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
