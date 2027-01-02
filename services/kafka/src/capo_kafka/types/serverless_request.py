"""Generated from Smithy shape ``com.amazonaws.kafka#ServerlessRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_vpc_config
    import capo_kafka.types.serverless_client_authentication


class ServerlessRequest(TypedDict, closed=True):
    vpc_configs: NotRequired["capo_kafka.types.__list_of_vpc_config.__listOfVpcConfig"]
    """<p>The configuration of the Amazon VPCs for the cluster.</p>"""
    client_authentication: NotRequired[
        "capo_kafka.types.serverless_client_authentication.ServerlessClientAuthentication"
    ]
    """<p>Includes all client authentication information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServerlessRequest) -> dict:
    out: dict = {}
    if "vpc_configs" in value:
        import capo_kafka.types.__list_of_vpc_config

        out["vpcConfigs"] = capo_kafka.types.__list_of_vpc_config._serialize_json(
            value["vpc_configs"]
        )
    if "client_authentication" in value:
        import capo_kafka.types.serverless_client_authentication

        out["clientAuthentication"] = (
            capo_kafka.types.serverless_client_authentication._serialize_json(
                value["client_authentication"]
            )
        )
    return out
