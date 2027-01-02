"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateAggregatorV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class UpdateAggregatorV2Request(TypedDict, closed=True):
    aggregator_v2_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the Aggregator V2.</p>"""
    region_linking_mode: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Determines how Amazon Web Services Regions should be linked to the Aggregator V2.</p>"""
    linked_regions: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>A list of Amazon Web Services Regions linked to the aggegation Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAggregatorV2Request) -> dict:
    out: dict = {}
    if "region_linking_mode" in value:
        out["RegionLinkingMode"] = value["region_linking_mode"]
    if "linked_regions" in value:
        import capo_securityhub.types.string_list

        out["LinkedRegions"] = capo_securityhub.types.string_list._serialize_json(
            value["linked_regions"]
        )
    return out
