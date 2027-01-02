"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModuleAliasSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_flow_module_description
    import capo_connect.types.contact_flow_module_name
    import capo_connect.types.resource_id
    import capo_connect.types.resource_version
    import capo_connect.types.timestamp


class ContactFlowModuleAliasSummary(TypedDict, closed=True):
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow module alias.</p>"""
    alias_id: NotRequired["capo_connect.types.resource_id.ResourceId"]
    """<p>The identifier of the alias.</p>"""
    version: NotRequired["capo_connect.types.resource_version.ResourceVersion"]
    """<p>The version of the flow module.</p>"""
    alias_name: NotRequired[
        "capo_connect.types.contact_flow_module_name.ContactFlowModuleName"
    ]
    """<p>The name of the alias.</p>"""
    alias_description: NotRequired[
        "capo_connect.types.contact_flow_module_description.ContactFlowModuleDescription"
    ]
    """<p>The description of the alias.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactFlowModuleAliasSummary:
    out: ContactFlowModuleAliasSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AliasId") is not None:
        out["alias_id"] = data["AliasId"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("AliasName") is not None:
        out["alias_name"] = data["AliasName"]
    if data.get("AliasDescription") is not None:
        out["alias_description"] = data["AliasDescription"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    return out
