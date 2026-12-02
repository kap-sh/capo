"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DefaultEnvironmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_amplifygen3.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_environment_type
    import capo_amplifygen3.types.environment_backend_config_request
    import capo_amplifygen3.types.environment_network_config_request
    import capo_amplifygen3.types.environment_permissions_config_request


class DefaultEnvironmentConfiguration(TypedDict, closed=True):
    environment_type: "capo_amplifygen3.types.app_environment_type.AppEnvironmentType"
    """<p>The type of the environment that these settings apply to.</p>"""
    environment_permissions_config: "capo_amplifygen3.types.environment_permissions_config_request.EnvironmentPermissionsConfigRequest"
    """<p>The IAM role settings for the environment.</p>"""
    environment_network_config: NotRequired[
        "capo_amplifygen3.types.environment_network_config_request.EnvironmentNetworkConfigRequest"
    ]
    """<p>The VPC network configuration for the environment's build and server-side rendering compute.</p>"""
    backend: NotRequired[
        "capo_amplifygen3.types.environment_backend_config_request.EnvironmentBackendConfigRequest"
    ]
    """<p>The backend settings for the environment. You can specify this only when the app has a backend.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DefaultEnvironmentConfiguration) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.app_environment_type

    out["EnvironmentType"] = capo_amplifygen3.types.app_environment_type.serialize_json(
        value["environment_type"]
    )
    import capo_amplifygen3.types.environment_permissions_config_request

    out["EnvironmentPermissionsConfig"] = (
        capo_amplifygen3.types.environment_permissions_config_request.serialize_json(
            value["environment_permissions_config"]
        )
    )
    if "environment_network_config" in value:
        import capo_amplifygen3.types.environment_network_config_request

        out["EnvironmentNetworkConfig"] = (
            capo_amplifygen3.types.environment_network_config_request.serialize_json(
                value["environment_network_config"]
            )
        )
    if "backend" in value:
        import capo_amplifygen3.types.environment_backend_config_request

        out["Backend"] = (
            capo_amplifygen3.types.environment_backend_config_request.serialize_json(
                value["backend"]
            )
        )
    return out


def deserialize_json(data: dict) -> DefaultEnvironmentConfiguration:
    out: DefaultEnvironmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentType") is not None:
        import capo_amplifygen3.types.app_environment_type

        out["environment_type"] = (
            capo_amplifygen3.types.app_environment_type.deserialize_json(
                data["EnvironmentType"]
            )
        )
    else:
        import typing

        out["environment_type"] = typing.cast(
            "capo_amplifygen3.types.app_environment_type.AppEnvironmentType", ""
        )
    if data.get("EnvironmentPermissionsConfig") is not None:
        import capo_amplifygen3.types.environment_permissions_config_request

        out["environment_permissions_config"] = (
            capo_amplifygen3.types.environment_permissions_config_request.deserialize_json(
                data["EnvironmentPermissionsConfig"]
            )
        )
    else:
        raise DeserializationError(
            "DefaultEnvironmentConfiguration.environment_permissions_config required"
        )
    if data.get("EnvironmentNetworkConfig") is not None:
        import capo_amplifygen3.types.environment_network_config_request

        out["environment_network_config"] = (
            capo_amplifygen3.types.environment_network_config_request.deserialize_json(
                data["EnvironmentNetworkConfig"]
            )
        )
    if data.get("Backend") is not None:
        import capo_amplifygen3.types.environment_backend_config_request

        out["backend"] = (
            capo_amplifygen3.types.environment_backend_config_request.deserialize_json(
                data["Backend"]
            )
        )
    return out
