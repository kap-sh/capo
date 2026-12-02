"""Generated from Smithy shape ``com.amazonaws.quicksight#ClientSecretConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.client_secret_configuration_detail
    import capo_quicksight.types.client_secret_source_type


class ClientSecretConfiguration(TypedDict, closed=True):
    client_secret_source_type: (
        "capo_quicksight.types.client_secret_source_type.ClientSecretSourceType"
    )
    """<p>The source of the client secret. The only valid value is <code>IDP_PROVIDED</code>: your IdP issued the secret value.</p>"""
    client_secret_configuration_detail: NotRequired[
        "capo_quicksight.types.client_secret_configuration_detail.ClientSecretConfigurationDetail"
    ]
    """<p>The details of the client secret. This is required when the <code>ClientSecretSourceType</code> is <code>IDP_PROVIDED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ClientSecretConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.client_secret_source_type

    out["ClientSecretSourceType"] = (
        capo_quicksight.types.client_secret_source_type.serialize_json(
            value["client_secret_source_type"]
        )
    )
    if "client_secret_configuration_detail" in value:
        import capo_quicksight.types.client_secret_configuration_detail

        out["ClientSecretConfigurationDetail"] = (
            capo_quicksight.types.client_secret_configuration_detail.serialize_json(
                value["client_secret_configuration_detail"]
            )
        )
    return out


def deserialize_json(data: dict) -> ClientSecretConfiguration:
    out: ClientSecretConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ClientSecretSourceType") is not None:
        import capo_quicksight.types.client_secret_source_type

        out["client_secret_source_type"] = (
            capo_quicksight.types.client_secret_source_type.deserialize_json(
                data["ClientSecretSourceType"]
            )
        )
    else:
        import typing

        out["client_secret_source_type"] = typing.cast(
            "capo_quicksight.types.client_secret_source_type.ClientSecretSourceType", ""
        )
    if data.get("ClientSecretConfigurationDetail") is not None:
        import capo_quicksight.types.client_secret_configuration_detail

        out["client_secret_configuration_detail"] = (
            capo_quicksight.types.client_secret_configuration_detail.deserialize_json(
                data["ClientSecretConfigurationDetail"]
            )
        )
    return out
