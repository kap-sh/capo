"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#EndpointConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.lambda_config

EndpointConfig = TypedDict(
    "EndpointConfig",
    {
        "lambda": NotRequired[
            "capo_iot_managed_integrations.types.lambda_config.LambdaConfig"
        ],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointConfig) -> dict:
    out: dict = {}
    if "lambda" in value:
        import capo_iot_managed_integrations.types.lambda_config

        out["lambda"] = (
            capo_iot_managed_integrations.types.lambda_config._serialize_json(
                value["lambda"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EndpointConfig:
    out: EndpointConfig = {}  # type: ignore[typeddict-item]
    if data.get("lambda") is not None:
        import capo_iot_managed_integrations.types.lambda_config

        out["lambda"] = (
            capo_iot_managed_integrations.types.lambda_config._deserialize_json(
                data["lambda"]
            )
        )
    return out
