"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifyClientPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.client_properties
    import capo_workspaces.types.non_empty_string


class ModifyClientPropertiesRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.non_empty_string.NonEmptyString"
    """<p>The resource identifiers, in the form of directory IDs.</p>"""
    client_properties: "capo_workspaces.types.client_properties.ClientProperties"
    """<p>Information about the Amazon WorkSpaces client.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyClientPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.client_properties

    out["ClientProperties"] = (
        capo_workspaces.types.client_properties._serialize_aws_json_1_1(
            value["client_properties"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifyClientPropertiesRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_workspaces.types.client_properties

    out["ClientProperties"] = capo_workspaces.types.client_properties._serialize_cbor(
        value["client_properties"]
    )
    return out
