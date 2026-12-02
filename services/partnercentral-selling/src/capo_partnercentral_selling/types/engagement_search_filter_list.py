"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_filter

EngagementSearchFilterList: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_search_filter.EngagementSearchFilter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchFilterList) -> list:
    import capo_partnercentral_selling.types.engagement_search_filter

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.engagement_search_filter.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> EngagementSearchFilterList:
    import capo_partnercentral_selling.types.engagement_search_filter

    out: EngagementSearchFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.engagement_search_filter.deserialize_aws_json_1_0(
                item
            )
        )
    return out


def redact_sensitive(value: EngagementSearchFilterList) -> list[Any]:
    import capo_partnercentral_selling.types.engagement_search_filter

    return [
        capo_partnercentral_selling.types.engagement_search_filter.redact_sensitive(
            item
        )
        for item in value
    ]
