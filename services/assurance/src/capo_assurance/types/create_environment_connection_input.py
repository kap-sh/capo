"""Generated from Smithy shape ``com.amazonaws.assurance#CreateEnvironmentConnectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_provider_config
    import capo_assurance.types.environment_arn


class CreateEnvironmentConnectionInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    provider_config: (
        "capo_assurance.types.connection_provider_config.ConnectionProviderConfig"
    )
    """<p>The evidence source to connect. Set exactly one member.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateEnvironmentConnectionInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    import capo_assurance.types.connection_provider_config

    out["providerConfig"] = (
        capo_assurance.types.connection_provider_config._serialize_cbor(
            value["provider_config"]
        )
    )
    return out
