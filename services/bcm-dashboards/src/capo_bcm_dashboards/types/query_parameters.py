"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#QueryParameters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bcm_dashboards.errors import DeserializationError, SerializationError
from capo_bcm_dashboards.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.cost_and_usage_query
    import capo_bcm_dashboards.types.reservation_coverage_query
    import capo_bcm_dashboards.types.reservation_utilization_query
    import capo_bcm_dashboards.types.savings_plans_coverage_query
    import capo_bcm_dashboards.types.savings_plans_utilization_query


class QueryParametersCostAndUsageMember(TypedDict, closed=True):
    costAndUsage: "capo_bcm_dashboards.types.cost_and_usage_query.CostAndUsageQuery"


class QueryParametersSavingsPlansCoverageMember(TypedDict, closed=True):
    savingsPlansCoverage: "capo_bcm_dashboards.types.savings_plans_coverage_query.SavingsPlansCoverageQuery"


class QueryParametersSavingsPlansUtilizationMember(TypedDict, closed=True):
    savingsPlansUtilization: "capo_bcm_dashboards.types.savings_plans_utilization_query.SavingsPlansUtilizationQuery"


class QueryParametersReservationCoverageMember(TypedDict, closed=True):
    reservationCoverage: (
        "capo_bcm_dashboards.types.reservation_coverage_query.ReservationCoverageQuery"
    )


class QueryParametersReservationUtilizationMember(TypedDict, closed=True):
    reservationUtilization: "capo_bcm_dashboards.types.reservation_utilization_query.ReservationUtilizationQuery"


QueryParameters: TypeAlias = (
    QueryParametersCostAndUsageMember
    | QueryParametersSavingsPlansCoverageMember
    | QueryParametersSavingsPlansUtilizationMember
    | QueryParametersReservationCoverageMember
    | QueryParametersReservationUtilizationMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: QueryParameters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"QueryParameters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "costAndUsage" in value:
        import capo_bcm_dashboards.types.cost_and_usage_query

        return {
            "costAndUsage": capo_bcm_dashboards.types.cost_and_usage_query._serialize_aws_json_1_0(
                value["costAndUsage"]
            )
        }
    elif "savingsPlansCoverage" in value:
        import capo_bcm_dashboards.types.savings_plans_coverage_query

        return {
            "savingsPlansCoverage": capo_bcm_dashboards.types.savings_plans_coverage_query._serialize_aws_json_1_0(
                value["savingsPlansCoverage"]
            )
        }
    elif "savingsPlansUtilization" in value:
        import capo_bcm_dashboards.types.savings_plans_utilization_query

        return {
            "savingsPlansUtilization": capo_bcm_dashboards.types.savings_plans_utilization_query._serialize_aws_json_1_0(
                value["savingsPlansUtilization"]
            )
        }
    elif "reservationCoverage" in value:
        import capo_bcm_dashboards.types.reservation_coverage_query

        return {
            "reservationCoverage": capo_bcm_dashboards.types.reservation_coverage_query._serialize_aws_json_1_0(
                value["reservationCoverage"]
            )
        }
    elif "reservationUtilization" in value:
        import capo_bcm_dashboards.types.reservation_utilization_query

        return {
            "reservationUtilization": capo_bcm_dashboards.types.reservation_utilization_query._serialize_aws_json_1_0(
                value["reservationUtilization"]
            )
        }
    else:
        raise SerializationError("QueryParameters: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> QueryParameters:
    if data.get("costAndUsage") is not None:
        import capo_bcm_dashboards.types.cost_and_usage_query

        return {
            "costAndUsage": capo_bcm_dashboards.types.cost_and_usage_query._deserialize_aws_json_1_0(
                data["costAndUsage"]
            )
        }
    elif data.get("savingsPlansCoverage") is not None:
        import capo_bcm_dashboards.types.savings_plans_coverage_query

        return {
            "savingsPlansCoverage": capo_bcm_dashboards.types.savings_plans_coverage_query._deserialize_aws_json_1_0(
                data["savingsPlansCoverage"]
            )
        }
    elif data.get("savingsPlansUtilization") is not None:
        import capo_bcm_dashboards.types.savings_plans_utilization_query

        return {
            "savingsPlansUtilization": capo_bcm_dashboards.types.savings_plans_utilization_query._deserialize_aws_json_1_0(
                data["savingsPlansUtilization"]
            )
        }
    elif data.get("reservationCoverage") is not None:
        import capo_bcm_dashboards.types.reservation_coverage_query

        return {
            "reservationCoverage": capo_bcm_dashboards.types.reservation_coverage_query._deserialize_aws_json_1_0(
                data["reservationCoverage"]
            )
        }
    elif data.get("reservationUtilization") is not None:
        import capo_bcm_dashboards.types.reservation_utilization_query

        return {
            "reservationUtilization": capo_bcm_dashboards.types.reservation_utilization_query._deserialize_aws_json_1_0(
                data["reservationUtilization"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("QueryParameters: no recognized variant key")
