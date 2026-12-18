"""Generated from Smithy shape ``com.amazonaws.outposts#GetRenewalPricingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.outpost_identifier


class GetRenewalPricingInput(TypedDict, closed=True):
    outpost_identifier: "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    """<p>The ID or ARN of the Outpost.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRenewalPricingInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRenewalPricingInput:
    out: GetRenewalPricingInput = {}  # type: ignore[typeddict-item]
    if data.get("OutpostIdentifier") is not None:
        out["outpost_identifier"] = data["OutpostIdentifier"]
    else:
        out["outpost_identifier"] = ""
    return out
