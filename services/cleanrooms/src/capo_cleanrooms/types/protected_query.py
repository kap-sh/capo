"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQuery``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cleanrooms.types.account_id
    import capo_cleanrooms.types.compute_configuration
    import capo_cleanrooms.types.differential_privacy_parameters
    import capo_cleanrooms.types.membership_arn
    import capo_cleanrooms.types.protected_query_error
    import capo_cleanrooms.types.protected_query_result
    import capo_cleanrooms.types.protected_query_result_configuration
    import capo_cleanrooms.types.protected_query_sql_parameters
    import capo_cleanrooms.types.protected_query_statistics
    import capo_cleanrooms.types.protected_query_status
    import capo_cleanrooms.types.uuid


class ProtectedQuery(TypedDict, closed=True):
    id: "capo_cleanrooms.types.uuid.UUID"
    """<p>The identifier for a protected query instance.</p>"""
    membership_id: "capo_cleanrooms.types.uuid.UUID"
    """<p>The identifier for the membership.</p>"""
    membership_arn: "capo_cleanrooms.types.membership_arn.MembershipArn"
    """<p>The ARN of the membership.</p>"""
    create_time: "datetime.datetime"
    """<p>The time at which the protected query was created.</p>"""
    sql_parameters: NotRequired[
        "capo_cleanrooms.types.protected_query_sql_parameters.ProtectedQuerySQLParameters"
    ]
    """<p>The protected query SQL parameters.</p>"""
    status: "capo_cleanrooms.types.protected_query_status.ProtectedQueryStatus"
    """<p>The status of the query.</p>"""
    result_configuration: NotRequired[
        "capo_cleanrooms.types.protected_query_result_configuration.ProtectedQueryResultConfiguration"
    ]
    """<p>Contains any details needed to write the query results.</p>"""
    statistics: NotRequired[
        "capo_cleanrooms.types.protected_query_statistics.ProtectedQueryStatistics"
    ]
    """<p>Statistics about protected query execution.</p>"""
    result: NotRequired[
        "capo_cleanrooms.types.protected_query_result.ProtectedQueryResult"
    ]
    """<p>The result of the protected query.</p>"""
    error: NotRequired[
        "capo_cleanrooms.types.protected_query_error.ProtectedQueryError"
    ]
    """<p>An error thrown by the protected query.</p>"""
    differential_privacy: NotRequired[
        "capo_cleanrooms.types.differential_privacy_parameters.DifferentialPrivacyParameters"
    ]
    """<p>The sensitivity parameters of the differential privacy results of the protected query.</p>"""
    compute_configuration: NotRequired[
        "capo_cleanrooms.types.compute_configuration.ComputeConfiguration"
    ]
    """<p> The compute configuration for the protected query.</p>"""
    query_compute_payer_account_id: NotRequired[
        "capo_cleanrooms.types.account_id.AccountId"
    ]
    """<p>The account ID of the member that pays for the query compute costs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedQuery:
    out: ProtectedQuery = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("membershipId") is not None:
        out["membership_id"] = data["membershipId"]
    else:
        out["membership_id"] = ""
    if data.get("membershipArn") is not None:
        out["membership_arn"] = data["membershipArn"]
    else:
        out["membership_arn"] = ""
    if data.get("createTime") is not None:
        import capo_cleanrooms.types._prelude.timestamp

        out["create_time"] = capo_cleanrooms.types._prelude.timestamp._deserialize_json(
            data["createTime"]
        )
    else:
        import datetime

        out["create_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("sqlParameters") is not None:
        import capo_cleanrooms.types.protected_query_sql_parameters

        out["sql_parameters"] = (
            capo_cleanrooms.types.protected_query_sql_parameters._deserialize_json(
                data["sqlParameters"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("resultConfiguration") is not None:
        import capo_cleanrooms.types.protected_query_result_configuration

        out["result_configuration"] = (
            capo_cleanrooms.types.protected_query_result_configuration._deserialize_json(
                data["resultConfiguration"]
            )
        )
    if data.get("statistics") is not None:
        import capo_cleanrooms.types.protected_query_statistics

        out["statistics"] = (
            capo_cleanrooms.types.protected_query_statistics._deserialize_json(
                data["statistics"]
            )
        )
    if data.get("result") is not None:
        import capo_cleanrooms.types.protected_query_result

        out["result"] = capo_cleanrooms.types.protected_query_result._deserialize_json(
            data["result"]
        )
    if data.get("error") is not None:
        import capo_cleanrooms.types.protected_query_error

        out["error"] = capo_cleanrooms.types.protected_query_error._deserialize_json(
            data["error"]
        )
    if data.get("differentialPrivacy") is not None:
        import capo_cleanrooms.types.differential_privacy_parameters

        out["differential_privacy"] = (
            capo_cleanrooms.types.differential_privacy_parameters._deserialize_json(
                data["differentialPrivacy"]
            )
        )
    if data.get("computeConfiguration") is not None:
        import capo_cleanrooms.types.compute_configuration

        out["compute_configuration"] = (
            capo_cleanrooms.types.compute_configuration._deserialize_json(
                data["computeConfiguration"]
            )
        )
    if data.get("queryComputePayerAccountId") is not None:
        out["query_compute_payer_account_id"] = data["queryComputePayerAccountId"]
    return out


def _redact_sensitive(value: ProtectedQuery) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sql_parameters" in value:
        out["sql_parameters"] = "*** Sensitive Data Redacted ***"
    return out
