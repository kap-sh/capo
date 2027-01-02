"""Generated from Smithy shape ``com.amazonaws.assurance#Requirement``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.requirement_description
    import capo_assurance.types.requirement_id


class Requirement(TypedDict, closed=True):
    id: "capo_assurance.types.requirement_id.RequirementId"
    """<p>The unique identifier of the requirement.</p>"""
    description: "capo_assurance.types.requirement_description.RequirementDescription"
    """<p>A description of the requirement.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Requirement) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["description"] = value["description"]
    return out


def _deserialize_cbor(data: dict) -> Requirement:
    out: Requirement = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    return out
