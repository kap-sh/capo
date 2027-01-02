"""Generated from Smithy shape ``com.amazonaws.outposts#UpdateOutpostInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.outpost_description
    import capo_outposts.types.outpost_id
    import capo_outposts.types.outpost_name
    import capo_outposts.types.supported_hardware_type


class UpdateOutpostInput(TypedDict, closed=True):
    outpost_id: "capo_outposts.types.outpost_id.OutpostId"
    """<p> The ID or ARN of the Outpost. </p>"""
    name: NotRequired["capo_outposts.types.outpost_name.OutpostName"]
    description: NotRequired[
        "capo_outposts.types.outpost_description.OutpostDescription"
    ]
    supported_hardware_type: NotRequired[
        "capo_outposts.types.supported_hardware_type.SupportedHardwareType"
    ]
    """<p> The type of hardware for this Outpost. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateOutpostInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "supported_hardware_type" in value:
        import capo_outposts.types.supported_hardware_type

        out["SupportedHardwareType"] = (
            capo_outposts.types.supported_hardware_type._serialize_json(
                value["supported_hardware_type"]
            )
        )
    return out
