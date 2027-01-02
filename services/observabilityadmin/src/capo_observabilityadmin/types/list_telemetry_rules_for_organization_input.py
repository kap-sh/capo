"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ListTelemetryRulesForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.account_identifiers
    import capo_observabilityadmin.types.list_telemetry_rules_for_organization_max_results
    import capo_observabilityadmin.types.next_token
    import capo_observabilityadmin.types.organization_unit_identifiers


class ListTelemetryRulesForOrganizationInput(TypedDict, closed=True):
    rule_name_prefix: NotRequired["str"]
    """<p> A string to filter organization telemetry rules whose names begin with the specified prefix. </p>"""
    source_account_ids: NotRequired[
        "capo_observabilityadmin.types.account_identifiers.AccountIdentifiers"
    ]
    """<p> The list of account IDs to filter organization telemetry rules by their source accounts. </p>"""
    source_organization_unit_ids: NotRequired[
        "capo_observabilityadmin.types.organization_unit_identifiers.OrganizationUnitIdentifiers"
    ]
    """<p> The list of organizational unit IDs to filter organization telemetry rules by their source organizational units. </p>"""
    max_results: NotRequired[
        "capo_observabilityadmin.types.list_telemetry_rules_for_organization_max_results.ListTelemetryRulesForOrganizationMaxResults"
    ]
    """<p> The maximum number of organization telemetry rules to return in a single call. </p>"""
    next_token: NotRequired["capo_observabilityadmin.types.next_token.NextToken"]
    """<p> The token for the next set of results. A previous call generates this token. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListTelemetryRulesForOrganizationInput) -> dict:
    out: dict = {}
    if "rule_name_prefix" in value:
        out["RuleNamePrefix"] = value["rule_name_prefix"]
    if "source_account_ids" in value:
        import capo_observabilityadmin.types.account_identifiers

        out["SourceAccountIds"] = (
            capo_observabilityadmin.types.account_identifiers._serialize_json(
                value["source_account_ids"]
            )
        )
    if "source_organization_unit_ids" in value:
        import capo_observabilityadmin.types.organization_unit_identifiers

        out["SourceOrganizationUnitIds"] = (
            capo_observabilityadmin.types.organization_unit_identifiers._serialize_json(
                value["source_organization_unit_ids"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
