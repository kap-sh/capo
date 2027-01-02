"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetConfiguredTableAnalysisRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_analysis_rule_type
    import capo_cleanrooms.types.configured_table_identifier


class GetConfiguredTableAnalysisRuleInput(TypedDict, closed=True):
    configured_table_identifier: (
        "capo_cleanrooms.types.configured_table_identifier.ConfiguredTableIdentifier"
    )
    """<p>The unique identifier for the configured table to retrieve. Currently accepts the configured table ID.</p>"""
    analysis_rule_type: "capo_cleanrooms.types.configured_table_analysis_rule_type.ConfiguredTableAnalysisRuleType"
    """<p>The analysis rule to be retrieved. Configured table analysis rules are uniquely identified by their configured table identifier and analysis rule type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfiguredTableAnalysisRuleInput) -> dict:
    out: dict = {}
    return out
