"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowModuleAliasInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_flow_module_alias
    import capo_connect.types.contact_flow_module_description
    import capo_connect.types.region_name
    import capo_connect.types.resource_id
    import capo_connect.types.resource_version
    import capo_connect.types.timestamp


class ContactFlowModuleAliasInfo(TypedDict, closed=True):
    contact_flow_module_id: NotRequired["capo_connect.types.resource_id.ResourceId"]
    """<p>The identifier of the flow module.</p>"""
    contact_flow_module_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the flow module.</p>"""
    alias_id: NotRequired[
        "capo_connect.types.contact_flow_module_alias.ContactFlowModuleAlias"
    ]
    """<p>The identifier of the alias.</p>"""
    version: NotRequired["capo_connect.types.resource_version.ResourceVersion"]
    """<p>The version of the flow module.</p>"""
    name: NotRequired[
        "capo_connect.types.contact_flow_module_alias.ContactFlowModuleAlias"
    ]
    """<p>The name of the alias.</p>"""
    description: NotRequired[
        "capo_connect.types.contact_flow_module_description.ContactFlowModuleDescription"
    ]
    """<p>The description of the alias.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactFlowModuleAliasInfo:
    out: ContactFlowModuleAliasInfo = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModuleId") is not None:
        out["contact_flow_module_id"] = data["ContactFlowModuleId"]
    if data.get("ContactFlowModuleArn") is not None:
        out["contact_flow_module_arn"] = data["ContactFlowModuleArn"]
    if data.get("AliasId") is not None:
        out["alias_id"] = data["AliasId"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    return out
