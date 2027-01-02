"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListCentralizationRulesForOrganizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.centralization_rule_summaries
    import capo_observabilityadmin.types.next_token


class ListCentralizationRulesForOrganizationOutput(TypedDict, closed=True):
    centralization_rule_summaries: NotRequired[
        "capo_observabilityadmin.types.centralization_rule_summaries.CentralizationRuleSummaries"
    ]
    """<p>A list of centralization rule summaries.</p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p>A token to resume pagination of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCentralizationRulesForOrganizationOutput:
    out: ListCentralizationRulesForOrganizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("CentralizationRuleSummaries") is not None:
        import capo_observabilityadmin.types.centralization_rule_summaries

        out["centralization_rule_summaries"] = (
            capo_observabilityadmin.types.centralization_rule_summaries._deserialize_json(
                data["CentralizationRuleSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
