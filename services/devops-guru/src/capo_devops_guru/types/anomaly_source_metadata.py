"""Generated from Smithy shape ``com.amazonaws.devopsguru#AnomalySourceMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.anomaly_source
    import capo_devops_guru.types.resource_name
    import capo_devops_guru.types.resource_type


class AnomalySourceMetadata(TypedDict, closed=True):
    source: NotRequired["capo_devops_guru.types.anomaly_source.AnomalySource"]
    """<p>The source of the anomaly.</p>"""
    source_resource_name: NotRequired[
        "capo_devops_guru.types.resource_name.ResourceName"
    ]
    """<p>The name of the anomaly's resource.</p>"""
    source_resource_type: NotRequired[
        "capo_devops_guru.types.resource_type.ResourceType"
    ]
    """<p>The anomaly's resource type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalySourceMetadata:
    out: AnomalySourceMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    if data.get("SourceResourceName") is not None:
        out["source_resource_name"] = data["SourceResourceName"]
    if data.get("SourceResourceType") is not None:
        out["source_resource_type"] = data["SourceResourceType"]
    return out
