"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListTelemetryRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.list_telemetry_rules_max_results
    import capo_observabilityadmin.types.next_token


class ListTelemetryRulesInput(TypedDict, closed=True):
    rule_name_prefix: NotRequired["str"]
    """<p> A string to filter telemetry rules whose names begin with the specified prefix. </p>"""
    max_results: NotRequired[
        "capo_observabilityadmin.types.list_telemetry_rules_max_results.ListTelemetryRulesMaxResults"
    ]
    """<p> The maximum number of telemetry rules to return in a single call. </p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p> The token for the next set of results. A previous call generates this token. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTelemetryRulesInput) -> dict:
    out: dict = {}
    if "rule_name_prefix" in value:
        out["RuleNamePrefix"] = value["rule_name_prefix"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
