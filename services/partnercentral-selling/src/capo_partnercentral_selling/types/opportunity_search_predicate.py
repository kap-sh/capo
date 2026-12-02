"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchPredicate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_filter_name
    import capo_partnercentral_selling.types.opportunity_search_filter_value


class OpportunitySearchPredicate(TypedDict, closed=True):
    key: "capo_partnercentral_selling.types.opportunity_search_filter_name.OpportunitySearchFilterName"
    """<p>The opportunity field that the condition applies to.</p>"""
    value: "capo_partnercentral_selling.types.opportunity_search_filter_value.OpportunitySearchFilterValue"
    """<p>The typed value the condition compares against. Specify one of the following:</p> <ul> <li> <p>A single string value – used by <code>EqualsTo</code>, and by <code>ContainsAny</code> or <code>ContainsAll</code> for a single-value match.</p> </li> <li> <p>A list of string values – used by <code>ContainsAny</code> or <code>ContainsAll</code> to match against multiple values.</p> </li> <li> <p>An integral numeric value – used by the range comparisons on integral numeric fields.</p> </li> <li> <p>A fractional numeric value – used by the range comparisons on numeric amount fields such as <code>EstimatedMrr</code>.</p> </li> <li> <p>A date-time value in RFC 3339 format – used by the range comparisons on date fields.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchPredicate) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.opportunity_search_filter_name

    out["Key"] = (
        capo_partnercentral_selling.types.opportunity_search_filter_name.serialize_aws_json_1_0(
            value["key"]
        )
    )
    import capo_partnercentral_selling.types.opportunity_search_filter_value

    out["Value"] = (
        capo_partnercentral_selling.types.opportunity_search_filter_value.serialize_aws_json_1_0(
            value["value"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchPredicate:
    out: OpportunitySearchPredicate = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_partnercentral_selling.types.opportunity_search_filter_name

        out["key"] = (
            capo_partnercentral_selling.types.opportunity_search_filter_name.deserialize_aws_json_1_0(
                data["Key"]
            )
        )
    else:
        import typing

        out["key"] = typing.cast(
            "capo_partnercentral_selling.types.opportunity_search_filter_name.OpportunitySearchFilterName",
            "",
        )
    if data.get("Value") is not None:
        import capo_partnercentral_selling.types.opportunity_search_filter_value

        out["value"] = (
            capo_partnercentral_selling.types.opportunity_search_filter_value.deserialize_aws_json_1_0(
                data["Value"]
            )
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(value: OpportunitySearchPredicate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        import capo_partnercentral_selling.types.opportunity_search_filter_value

        out["value"] = (
            capo_partnercentral_selling.types.opportunity_search_filter_value.redact_sensitive(
                value["value"]
            )
        )
    return out
