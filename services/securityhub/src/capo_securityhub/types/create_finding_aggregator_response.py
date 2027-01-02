"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateFindingAggregatorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class CreateFindingAggregatorResponse(TypedDict, closed=True):
    finding_aggregator_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the finding aggregator. You use the finding aggregator ARN to retrieve details for, update, and stop cross-Region aggregation.</p>"""
    finding_aggregation_region: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The home Region. Findings generated in linked Regions are replicated and sent to the home Region.</p>"""
    region_linking_mode: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Indicates whether to link all Regions, all Regions except for a list of excluded Regions, or a list of included Regions.</p>"""
    regions: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>The list of excluded Regions or included Regions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFindingAggregatorResponse:
    out: CreateFindingAggregatorResponse = {}  # type: ignore[typeddict-item]
    if data.get("FindingAggregatorArn") is not None:
        out["finding_aggregator_arn"] = data["FindingAggregatorArn"]
    if data.get("FindingAggregationRegion") is not None:
        out["finding_aggregation_region"] = data["FindingAggregationRegion"]
    if data.get("RegionLinkingMode") is not None:
        out["region_linking_mode"] = data["RegionLinkingMode"]
    if data.get("Regions") is not None:
        import capo_securityhub.types.string_list

        out["regions"] = capo_securityhub.types.string_list._deserialize_json(
            data["Regions"]
        )
    return out
