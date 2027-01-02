"""Generated from Smithy shape ``com.amazonaws.configservice#PutConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.connector_configuration
    import capo_config_service.types.tags_list


class PutConnectorRequest(TypedDict, closed=True):
    connector_configuration: (
        "capo_config_service.types.connector_configuration.ConnectorConfiguration"
    )
    """<p>The provider-specific configuration for connecting to the third-party cloud service provider.</p>"""
    tags: NotRequired["capo_config_service.types.tags_list.TagsList"]
    """<p>The tags for the connector. Each tag consists of a key and an optional value, both of which you define.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutConnectorRequest) -> dict:
    out: dict = {}
    import capo_config_service.types.connector_configuration

    out["ConnectorConfiguration"] = (
        capo_config_service.types.connector_configuration._serialize_aws_json_1_1(
            value["connector_configuration"]
        )
    )
    if "tags" in value:
        import capo_config_service.types.tags_list

        out["Tags"] = capo_config_service.types.tags_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
