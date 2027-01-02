"""Generated from Smithy shape ``com.amazonaws.cleanrooms#StartProtectedQueryInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.account_id
    import capo_cleanrooms.types.compute_configuration
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.protected_query_result_configuration
    import capo_cleanrooms.types.protected_query_sql_parameters
    import capo_cleanrooms.types.protected_query_type


class StartProtectedQueryInput(TypedDict, closed=True):
    type: "capo_cleanrooms.types.protected_query_type.ProtectedQueryType"
    """<p>The type of the protected query to be started.</p>"""
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>A unique identifier for the membership to run this query against. Currently accepts a membership ID.</p>"""
    sql_parameters: "capo_cleanrooms.types.protected_query_sql_parameters.ProtectedQuerySQLParameters"
    """<p>The protected SQL query parameters.</p>"""
    result_configuration: NotRequired[
        "capo_cleanrooms.types.protected_query_result_configuration.ProtectedQueryResultConfiguration"
    ]
    """<p>The details needed to write the query results.</p>"""
    compute_configuration: NotRequired[
        "capo_cleanrooms.types.compute_configuration.ComputeConfiguration"
    ]
    """<p> The compute configuration for the protected query.</p>"""
    query_compute_payer_account_id: NotRequired[
        "capo_cleanrooms.types.account_id.AccountId"
    ]
    """<p>The account ID of the member that pays for the query compute costs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartProtectedQueryInput) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    import capo_cleanrooms.types.protected_query_sql_parameters

    out["sqlParameters"] = (
        capo_cleanrooms.types.protected_query_sql_parameters._serialize_json(
            value["sql_parameters"]
        )
    )
    if "result_configuration" in value:
        import capo_cleanrooms.types.protected_query_result_configuration

        out["resultConfiguration"] = (
            capo_cleanrooms.types.protected_query_result_configuration._serialize_json(
                value["result_configuration"]
            )
        )
    if "compute_configuration" in value:
        import capo_cleanrooms.types.compute_configuration

        out["computeConfiguration"] = (
            capo_cleanrooms.types.compute_configuration._serialize_json(
                value["compute_configuration"]
            )
        )
    if "query_compute_payer_account_id" in value:
        out["queryComputePayerAccountId"] = value["query_compute_payer_account_id"]
    return out


def _redact_sensitive(value: StartProtectedQueryInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sql_parameters" in value:
        out["sql_parameters"] = "*** Sensitive Data Redacted ***"
    return out
