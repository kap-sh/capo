"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifyStreamingPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.directory_id
    import capo_workspaces.types.streaming_properties


class ModifyStreamingPropertiesRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The identifier of the resource.</p>"""
    streaming_properties: NotRequired[
        "capo_workspaces.types.streaming_properties.StreamingProperties"
    ]
    """<p>The streaming properties to configure.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyStreamingPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "streaming_properties" in value:
        import capo_workspaces.types.streaming_properties

        out["StreamingProperties"] = (
            capo_workspaces.types.streaming_properties._serialize_aws_json_1_1(
                value["streaming_properties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifyStreamingPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    if "streaming_properties" in value:
        import capo_workspaces.types.streaming_properties

        out["StreamingProperties"] = (
            capo_workspaces.types.streaming_properties._serialize_cbor(
                value["streaming_properties"]
            )
        )
    return out
