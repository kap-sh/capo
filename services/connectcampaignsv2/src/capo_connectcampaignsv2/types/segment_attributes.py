"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SegmentAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.segment_attribute_name
    import capo_connectcampaignsv2.types.segment_attribute_value

SegmentAttributes: TypeAlias = dict[
    "capo_connectcampaignsv2.types.segment_attribute_name.SegmentAttributeName",
    "capo_connectcampaignsv2.types.segment_attribute_value.SegmentAttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SegmentAttributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_connectcampaignsv2.types.segment_attribute_value

        out[key] = (
            capo_connectcampaignsv2.types.segment_attribute_value._serialize_json(value)
        )
    return out
