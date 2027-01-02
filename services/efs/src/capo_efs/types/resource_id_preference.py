"""Generated from Smithy shape ``com.amazonaws.efs#ResourceIdPreference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.resource_id_type
    import capo_efs.types.resources


class ResourceIdPreference(TypedDict, closed=True):
    resource_id_type: NotRequired["capo_efs.types.resource_id_type.ResourceIdType"]
    """<p>Identifies the EFS resource ID preference, either <code>LONG_ID</code> (17 characters) or <code>SHORT_ID</code> (8 characters).</p>"""
    resources: NotRequired["capo_efs.types.resources.Resources"]
    """<p>Identifies the Amazon EFS resources to which the ID preference setting applies, <code>FILE_SYSTEM</code> and <code>MOUNT_TARGET</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceIdPreference:
    out: ResourceIdPreference = {}  # type: ignore[typeddict-item]
    if data.get("ResourceIdType") is not None:
        import capo_efs.types.resource_id_type

        out["resource_id_type"] = capo_efs.types.resource_id_type._deserialize_json(
            data["ResourceIdType"]
        )
    if data.get("Resources") is not None:
        import capo_efs.types.resources

        out["resources"] = capo_efs.types.resources._deserialize_json(data["Resources"])
    return out
