"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchPredicate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_filter_name
    import capo_partnercentral_selling.types.engagement_search_filter_value


class EngagementSearchPredicate(TypedDict, closed=True):
    key: "capo_partnercentral_selling.types.engagement_search_filter_name.EngagementSearchFilterName"
    """<p>The engagement field that the condition applies to.</p>"""
    value: "capo_partnercentral_selling.types.engagement_search_filter_value.EngagementSearchFilterValue"
    """<p>The typed value the condition compares against.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchPredicate) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.engagement_search_filter_name

    out["Key"] = (
        capo_partnercentral_selling.types.engagement_search_filter_name.serialize_aws_json_1_0(
            value["key"]
        )
    )
    import capo_partnercentral_selling.types.engagement_search_filter_value

    out["Value"] = (
        capo_partnercentral_selling.types.engagement_search_filter_value.serialize_aws_json_1_0(
            value["value"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> EngagementSearchPredicate:
    out: EngagementSearchPredicate = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter_name

        out["key"] = (
            capo_partnercentral_selling.types.engagement_search_filter_name.deserialize_aws_json_1_0(
                data["Key"]
            )
        )
    else:
        import typing

        out["key"] = typing.cast(
            "capo_partnercentral_selling.types.engagement_search_filter_name.EngagementSearchFilterName",
            "",
        )
    if data.get("Value") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter_value

        out["value"] = (
            capo_partnercentral_selling.types.engagement_search_filter_value.deserialize_aws_json_1_0(
                data["Value"]
            )
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(value: EngagementSearchPredicate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        import capo_partnercentral_selling.types.engagement_search_filter_value

        out["value"] = (
            capo_partnercentral_selling.types.engagement_search_filter_value.redact_sensitive(
                value["value"]
            )
        )
    return out
