"""Generated from Smithy shape ``com.amazonaws.devopsagent#ReferenceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.resource_id


class ReferenceInput(TypedDict, closed=True):
    system: "str"
    """<p>The name of the external system</p>"""
    title: NotRequired["str"]
    """<p>Optional title for the reference</p>"""
    reference_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>The unique identifier in the external system</p>"""
    reference_url: "str"
    """<p>URL to access the reference in the external system</p>"""
    association_id: "capo_devops_agent.types.resource_id.ResourceId"
    """<p>Association identifier of the external system</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReferenceInput) -> dict:
    out: dict = {}
    out["system"] = value["system"]
    if "title" in value:
        out["title"] = value["title"]
    out["referenceId"] = value["reference_id"]
    out["referenceUrl"] = value["reference_url"]
    out["associationId"] = value["association_id"]
    return out
