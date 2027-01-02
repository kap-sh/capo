"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ServiceLevelObjectiveBudgetReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.attainment
    import capo_application_signals.types.budget_requests_remaining
    import capo_application_signals.types.budget_seconds_remaining
    import capo_application_signals.types.evaluation_type
    import capo_application_signals.types.goal
    import capo_application_signals.types.request_based_service_level_indicator
    import capo_application_signals.types.service_level_indicator
    import capo_application_signals.types.service_level_objective_arn
    import capo_application_signals.types.service_level_objective_budget_status
    import capo_application_signals.types.service_level_objective_name
    import capo_application_signals.types.total_budget_requests
    import capo_application_signals.types.total_budget_seconds


class ServiceLevelObjectiveBudgetReport(TypedDict, closed=True):
    arn: "capo_application_signals.types.service_level_objective_arn.ServiceLevelObjectiveArn"
    """<p>The ARN of the SLO that this report is for.</p>"""
    name: "capo_application_signals.types.service_level_objective_name.ServiceLevelObjectiveName"
    """<p>The name of the SLO that this report is for.</p>"""
    evaluation_type: NotRequired[
        "capo_application_signals.types.evaluation_type.EvaluationType"
    ]
    """<p>Displays whether this budget report is for a period-based SLO or a request-based SLO.</p>"""
    budget_status: "capo_application_signals.types.service_level_objective_budget_status.ServiceLevelObjectiveBudgetStatus"
    """<p>The status of this SLO, as it relates to the error budget for the entire time interval.</p> <ul> <li> <p> <code>OK</code> means that the SLO had remaining budget above the warning threshold, as of the time that you specified in <code>TimeStamp</code>.</p> </li> <li> <p> <code>WARNING</code> means that the SLO's remaining budget was below the warning threshold, as of the time that you specified in <code>TimeStamp</code>.</p> </li> <li> <p> <code>BREACHED</code> means that the SLO's budget was exhausted, as of the time that you specified in <code>TimeStamp</code>.</p> </li> <li> <p> <code>INSUFFICIENT_DATA</code> means that the specified start and end times were before the SLO was created, or that attainment data is missing.</p> </li> </ul>"""
    attainment: NotRequired["capo_application_signals.types.attainment.Attainment"]
    """<p>A number between 0 and 100 that represents the success percentage of your application compared to the goal set by the SLO.</p> <p>If this is a period-based SLO, the number is the percentage of time periods that the service has attained the SLO's attainment goal, as of the time of the request.</p> <p>If this is a request-based SLO, the number is the number of successful requests divided by the number of total requests, multiplied by 100, during the time range that you specified in your request.</p>"""
    total_budget_seconds: NotRequired[
        "capo_application_signals.types.total_budget_seconds.TotalBudgetSeconds"
    ]
    """<p>The total number of seconds in the error budget for the interval. This field is included only if the SLO is a period-based SLO.</p>"""
    budget_seconds_remaining: NotRequired[
        "capo_application_signals.types.budget_seconds_remaining.BudgetSecondsRemaining"
    ]
    """<p>The budget amount remaining before the SLO status becomes <code>BREACHING</code>, at the time specified in the <code>Timestemp</code> parameter of the request. If this value is negative, then the SLO is already in <code>BREACHING</code> status.</p> <p> This field is included only if the SLO is a period-based SLO.</p>"""
    total_budget_requests: NotRequired[
        "capo_application_signals.types.total_budget_requests.TotalBudgetRequests"
    ]
    """<p>This field is displayed only for request-based SLOs. It displays the total number of failed requests that can be tolerated during the time range between the start of the interval and the time stamp supplied in the budget report request. It is based on the total number of requests that occurred, and the percentage specified in the attainment goal. If the number of failed requests matches this number or is higher, then this SLO is currently breaching.</p> <p>This number can go up and down between reports with different time stamps, based on both how many total requests occur.</p>"""
    budget_requests_remaining: NotRequired[
        "capo_application_signals.types.budget_requests_remaining.BudgetRequestsRemaining"
    ]
    """<p>This field is displayed only for request-based SLOs. It displays the number of failed requests that can be tolerated before any more successful requests occur, and still have the application meet its SLO goal.</p> <p>This number can go up and down between different reports, based on both how many successful requests and how many failed requests occur in that time.</p>"""
    sli: NotRequired[
        "capo_application_signals.types.service_level_indicator.ServiceLevelIndicator"
    ]
    """<p>A structure that contains information about the performance metric that this SLO monitors.</p>"""
    request_based_sli: NotRequired[
        "capo_application_signals.types.request_based_service_level_indicator.RequestBasedServiceLevelIndicator"
    ]
    goal: NotRequired["capo_application_signals.types.goal.Goal"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceLevelObjectiveBudgetReport:
    out: ServiceLevelObjectiveBudgetReport = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("EvaluationType") is not None:
        import capo_application_signals.types.evaluation_type

        out["evaluation_type"] = (
            capo_application_signals.types.evaluation_type._deserialize_json(
                data["EvaluationType"]
            )
        )
    if data.get("BudgetStatus") is not None:
        import capo_application_signals.types.service_level_objective_budget_status

        out["budget_status"] = (
            capo_application_signals.types.service_level_objective_budget_status._deserialize_json(
                data["BudgetStatus"]
            )
        )
    else:
        import typing

        out["budget_status"] = typing.cast(
            "capo_application_signals.types.service_level_objective_budget_status.ServiceLevelObjectiveBudgetStatus",
            "",
        )
    if data.get("Attainment") is not None:
        out["attainment"] = float(data["Attainment"])
    if data.get("TotalBudgetSeconds") is not None:
        out["total_budget_seconds"] = data["TotalBudgetSeconds"]
    if data.get("BudgetSecondsRemaining") is not None:
        out["budget_seconds_remaining"] = data["BudgetSecondsRemaining"]
    if data.get("TotalBudgetRequests") is not None:
        out["total_budget_requests"] = data["TotalBudgetRequests"]
    if data.get("BudgetRequestsRemaining") is not None:
        out["budget_requests_remaining"] = data["BudgetRequestsRemaining"]
    if data.get("Sli") is not None:
        import capo_application_signals.types.service_level_indicator

        out["sli"] = (
            capo_application_signals.types.service_level_indicator._deserialize_json(
                data["Sli"]
            )
        )
    if data.get("RequestBasedSli") is not None:
        import capo_application_signals.types.request_based_service_level_indicator

        out["request_based_sli"] = (
            capo_application_signals.types.request_based_service_level_indicator._deserialize_json(
                data["RequestBasedSli"]
            )
        )
    if data.get("Goal") is not None:
        import capo_application_signals.types.goal

        out["goal"] = capo_application_signals.types.goal._deserialize_json(
            data["Goal"]
        )
    return out
