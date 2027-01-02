"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateAggregatorV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class CreateAggregatorV2Response(TypedDict, closed=True):
    aggregator_v2_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the AggregatorV2.</p>"""
    aggregation_region: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Web Services Region where data is aggregated.</p>"""
    region_linking_mode: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Determines how Regions are linked to an Aggregator V2.</p>"""
    linked_regions: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>The list of Regions that are linked to the aggregation Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAggregatorV2Response:
    out: CreateAggregatorV2Response = {}  # type: ignore[typeddict-item]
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
