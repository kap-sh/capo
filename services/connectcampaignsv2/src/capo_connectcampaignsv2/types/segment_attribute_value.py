"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SegmentAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.segment_attributes


class SegmentAttributeValue(TypedDict, closed=True):
    value_string: NotRequired["str"]
    """A string value."""
    value_integer: NotRequired["int"]
    """An integer value, e.g. ContactExpiry.ExpiryDuration in minutes."""
    value_map: NotRequired[
        "capo_connectcampaignsv2.types.segment_attributes.SegmentAttributes"
    ]
    """A nested map of segment attribute values."""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentAttributeValue) -> dict:
    out: dict = {}
    if "value_string" in value:
        out["valueString"] = value["value_string"]
    if "value_integer" in value:
        out["valueInteger"] = value["value_integer"]
    if "value_map" in value:
        import capo_connectcampaignsv2.types.segment_attributes

        out["valueMap"] = (
            capo_connectcampaignsv2.types.segment_attributes._serialize_json(
                value["value_map"]
            )
        )
    return out
