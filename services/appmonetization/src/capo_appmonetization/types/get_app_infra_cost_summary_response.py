"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppInfraCostSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.cost_group_list
    import capo_appmonetization.types.cost_type
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.currency
    import capo_appmonetization.types.infra_cost_summary_dimension
    import capo_appmonetization.types.timestamp


class GetAppInfraCostSummaryResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    cost_type: "capo_appmonetization.types.cost_type.CostType"
    """The cost data that this summary reflects (echoes the request)."""
    currency: "capo_appmonetization.types.currency.Currency"
    """The ISO 4217 currency code of the cost amounts."""
    group_by: "capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension"
    """The dimension that the summary is grouped by."""
    total: "capo_appmonetization.types.cost_value.CostValue"
    """The total cost for the window."""
    groups: "capo_appmonetization.types.cost_group_list.CostGroupList"
    """One row per value of the groupBy dimension (cost per service, user, or UTC day)."""
    started_at: "capo_appmonetization.types.timestamp.Timestamp"
    """Start of the reporting window the summary covers."""
    ended_at: "capo_appmonetization.types.timestamp.Timestamp"
    """End of the reporting window the summary covers."""
    updated_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the summary was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppInfraCostSummaryResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    import capo_appmonetization.types.cost_type

    out["costType"] = capo_appmonetization.types.cost_type.serialize_json(
        value["cost_type"]
    )
    import capo_appmonetization.types.currency

    out["currency"] = capo_appmonetization.types.currency.serialize_json(
        value["currency"]
    )
    import capo_appmonetization.types.infra_cost_summary_dimension

    out["groupBy"] = (
        capo_appmonetization.types.infra_cost_summary_dimension.serialize_json(
            value["group_by"]
        )
    )
    out["total"] = value["total"]
    import capo_appmonetization.types.cost_group_list

    out["groups"] = capo_appmonetization.types.cost_group_list.serialize_json(
        value["groups"]
    )
    import capo_appmonetization.types.timestamp

    out["startedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["started_at"]
    )
    import capo_appmonetization.types.timestamp

    out["endedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["ended_at"]
    )
    import capo_appmonetization.types.timestamp

    out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetAppInfraCostSummaryResponse:
    out: GetAppInfraCostSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("costType") is not None:
        import capo_appmonetization.types.cost_type

        out["cost_type"] = capo_appmonetization.types.cost_type.deserialize_json(
            data["costType"]
        )
    else:
        import typing

        out["cost_type"] = typing.cast(
            "capo_appmonetization.types.cost_type.CostType", ""
        )
    if data.get("currency") is not None:
        import capo_appmonetization.types.currency

        out["currency"] = capo_appmonetization.types.currency.deserialize_json(
            data["currency"]
        )
    else:
        import typing

        out["currency"] = typing.cast(
            "capo_appmonetization.types.currency.Currency", ""
        )
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.infra_cost_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.infra_cost_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    else:
        import typing

        out["group_by"] = typing.cast(
            "capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension",
            "",
        )
    if data.get("total") is not None:
        out["total"] = data["total"]
    else:
        out["total"] = ""
    if data.get("groups") is not None:
        import capo_appmonetization.types.cost_group_list

        out["groups"] = capo_appmonetization.types.cost_group_list.deserialize_json(
            data["groups"]
        )
    else:
        out["groups"] = []
    if data.get("startedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["started_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["startedAt"]
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["ended_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["endedAt"]
        )
    else:
        import datetime

        out["ended_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
