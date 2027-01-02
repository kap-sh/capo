"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.quote_specification_type
    import capo_outposts.types.rack_specification_details
    import capo_outposts.types.server_specification_details


class QuoteSpecification(TypedDict, closed=True):
    quote_specification_type: NotRequired[
        "capo_outposts.types.quote_specification_type.QuoteSpecificationType"
    ]
    """<p>The type of specification. Valid values are <code>NEW_RACK</code>, <code>UPDATED_RACK</code>, <code>EXISTING_RACK</code>, and <code>SERVER</code>.</p>"""
    existing_rack_specification_details: NotRequired[
        "capo_outposts.types.rack_specification_details.RackSpecificationDetails"
    ]
    """<p>The existing rack specification details, if the specification type is <code>UPDATED_RACK</code> or <code>EXISTING_RACK</code>.</p>"""
    final_rack_specification_details: NotRequired[
        "capo_outposts.types.rack_specification_details.RackSpecificationDetails"
    ]
    """<p>The final rack specification details after the quote is fulfilled.</p>"""
    server_specification_details: NotRequired[
        "capo_outposts.types.server_specification_details.ServerSpecificationDetails"
    ]
    """<p>The server specification details, if the specification type is <code>SERVER</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuoteSpecification:
    out: QuoteSpecification = {}  # type: ignore[typeddict-item]
    if data.get("QuoteSpecificationType") is not None:
        import capo_outposts.types.quote_specification_type

        out["quote_specification_type"] = (
            capo_outposts.types.quote_specification_type._deserialize_json(
                data["QuoteSpecificationType"]
            )
        )
    if data.get("ExistingRackSpecificationDetails") is not None:
        import capo_outposts.types.rack_specification_details

        out["existing_rack_specification_details"] = (
            capo_outposts.types.rack_specification_details._deserialize_json(
                data["ExistingRackSpecificationDetails"]
            )
        )
    if data.get("FinalRackSpecificationDetails") is not None:
        import capo_outposts.types.rack_specification_details

        out["final_rack_specification_details"] = (
            capo_outposts.types.rack_specification_details._deserialize_json(
                data["FinalRackSpecificationDetails"]
            )
        )
    if data.get("ServerSpecificationDetails") is not None:
        import capo_outposts.types.server_specification_details

        out["server_specification_details"] = (
            capo_outposts.types.server_specification_details._deserialize_json(
                data["ServerSpecificationDetails"]
            )
        )
    return out
