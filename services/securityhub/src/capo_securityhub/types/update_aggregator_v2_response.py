"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateAggregatorV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class UpdateAggregatorV2Response(TypedDict, closed=True):
    aggregator_v2_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the Aggregator V2.</p>"""
    aggregation_region: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Web Services Region where data is aggregated.</p>"""
    region_linking_mode: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Determines how Amazon Web Services Regions should be linked to the Aggregator V2.</p>"""
    linked_regions: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>A list of Amazon Web Services Regions linked to the aggegation Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAggregatorV2Response:
    out: UpdateAggregatorV2Response = {}  # type: ignore[typeddict-item]
    if data.get("AggregatorV2Arn") is not None:
        out["aggregator_v2_arn"] = data["AggregatorV2Arn"]
    if data.get("AggregationRegion") is not None:
        out["aggregation_region"] = data["AggregationRegion"]
    if data.get("RegionLinkingMode") is not None:
        out["region_linking_mode"] = data["RegionLinkingMode"]
    if data.get("LinkedRegions") is not None:
        import capo_securityhub.types.string_list

        out["linked_regions"] = capo_securityhub.types.string_list._deserialize_json(
            data["LinkedRegions"]
        )
    return out
