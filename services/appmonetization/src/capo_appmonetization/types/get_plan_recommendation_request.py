"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetPlanRecommendationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.alternative_inputs
    import capo_appmonetization.types.billable_action_list
    import capo_appmonetization.types.cost_inputs
    import capo_appmonetization.types.customer_segment
    import capo_appmonetization.types.feature_scores
    import capo_appmonetization.types.hourly_rate
    import capo_appmonetization.types.market_inputs
    import capo_appmonetization.types.plan_options
    import capo_appmonetization.types.plan_recommendation_app_name
    import capo_appmonetization.types.plan_recommendation_app_type
    import capo_appmonetization.types.request_context
    import capo_appmonetization.types.value_kind
    import capo_appmonetization.types.value_share


class GetPlanRecommendationRequest(TypedDict, closed=True):
    app_name: NotRequired[
        "capo_appmonetization.types.plan_recommendation_app_name.PlanRecommendationAppName"
    ]
    """Display name of the app, used in the rendered text. Absent: `your app`."""
    segment: "capo_appmonetization.types.customer_segment.CustomerSegment"
    """Who buys the app."""
    app_type: "capo_appmonetization.types.plan_recommendation_app_type.PlanRecommendationAppType"
    """Kind of app. It sets the service's usage and value benchmarks for this kind of app."""
    value_kind: NotRequired["capo_appmonetization.types.value_kind.ValueKind"]
    """What kind of value the app gives its users. Absent: PRODUCTIVITY. An experiential app has no time or money value, so with EXPERIENTIAL each of `actions[].minutesSaved`, `actions[].moneySaved`, `actions[].valuePerUse`, `hourlyRate` and `valueShare` that is sent is rejected. With EXPERIENTIAL, no `planOptions.publishedPrice` and no comparables used, a CONSUMER app is valued at the typical monthly price of public apps of its `appType` (there is none for API_WRAPPER), shown as an estimate. That estimate is not used when it is too close to a typical user's usage cost, so the estimate alone never makes the verdict NOT_MONETIZABLE. The estimate exists only for CONSUMER: a PROSUMER or ENTERPRISE experiential app with no `planOptions.publishedPrice` and no usable comparables is priced from cost (verdict COST_ONLY, or COST_NOT_CHECKED when costs are not checked: no `unitCost`, or `costs.source` NONE; confidence LOW)."""
    actions: "capo_appmonetization.types.billable_action_list.BillableActionList"
    """The things that your app charges for, each with its cost to serve, typical usage, and value to a customer. Names must be unique. Give a value basis (`minutesSaved`, `moneySaved` or `valuePerUse`, one per action) on every action or on none: when no action has a value basis and there is no experiential estimate (see `valueKind`), the price is based on cost (and comparables, if opted in, or `planOptions.publishedPrice`) and the confidence is LOW. Give `unitCost` on every action or on none."""
    hourly_rate: NotRequired["capo_appmonetization.types.hourly_rate.HourlyRate"]
    """What one hour of a customer's time is worth, in USD: the hourly rate of the person whose time the app saves. Required when any action has `minutesSaved`. There is no default. It is used only with `actions[].minutesSaved`: sent when no action has `minutesSaved`, or with `valueKind` EXPERIENTIAL, it is rejected."""
    value_share: NotRequired["capo_appmonetization.types.value_share.ValueShare"]
    """The most a typical customer would pay for the app, as a share of the time value it saves them (`minutesSaved` / 60 times `hourlyRate`). Above 1 when the minutes understate the value. The value of one use of an action with `minutesSaved` is `minutesSaved` / 60 times `hourlyRate` times the share; the share does not apply to `moneySaved` or `valuePerUse`. When an action's value is above 0, each outside option's `monthlyCost` is also weighed at this share (see `OutsideOption`). Absent: the service's benchmark share. For PROSUMER this value scales the service's benchmark share instead of replacing it. With usable comparables the recommended price uses the service's benchmark share for comparables instead, but this value still sets the price from the app's value alone, which the confidence and the texts compare with. Rejected unless an action's `minutesSaved`, `moneySaved` or `valuePerUse` is above 0 and, besides, an action has `minutesSaved` (0 counts) or an outside option's `monthlyCost` is above 0: otherwise it changes nothing (with no value above 0 there is no value estimate, and an outside option counts in full). Rejected with `valueKind` EXPERIENTIAL."""
    features: NotRequired["capo_appmonetization.types.feature_scores.FeatureScores"]
    """How this app scores on the characteristics customers decide on, and how much each one matters. Required when a comparable or an outside option in `alternatives` is scored by `features`, and used only then: sent when no comparable and no outside option is scored by `features`, it is rejected. A comparable with `alternatives.comparablesOptIn` OPTED_OUT is validated but not used, so `features` scored only against such comparables is validated with them and changes nothing. Absent: every comparable and outside option is scored by its `quality`."""
    costs: NotRequired["capo_appmonetization.types.cost_inputs.CostInputs"]
    """Cost inputs beyond each action's `unitCost`: where the costs came from, any costs that could not be priced, fixed monthly cost and target margins. Absent: `costs.source` is inferred from `actions[].unitCost`, and the costs count as complete but unconfirmed (see `costs.unknown`)."""
    alternatives: NotRequired[
        "capo_appmonetization.types.alternative_inputs.AlternativeInputs"
    ]
    """What customers could use instead of the app: comparable apps and what they do without any product. Absent: no comparables (`comparablesOptIn` OPTED_OUT) and no outside options."""
    market: NotRequired["capo_appmonetization.types.market_inputs.MarketInputs"]
    """Who the customers are, how many there are and, for a deployed app, how many pay today; and any checkout drop-off rates to use instead of the benchmarks. Absent: each member's default (see `MarketInputs`)."""
    plan_options: NotRequired["capo_appmonetization.types.plan_options.PlanOptions"]
    """The pricing model and optional plans to consider, prices to evaluate, and the developer's own price (`publishedPrice`). Absent: each member's default (see `PlanOptions`); the service chooses the pricing model and plans."""
    context: NotRequired["capo_appmonetization.types.request_context.RequestContext"]
    """Where the inputs came from, and notes on them. Changes no price, plan, verdict or confidence label: only how `summary` and `details` label and word the inputs. Absent: the rendered text uses default labels."""


# --- restJson1 ser/de ---
def serialize_json(value: GetPlanRecommendationRequest) -> dict:
    out: dict = {}
    if "app_name" in value:
        out["appName"] = value["app_name"]
    import capo_appmonetization.types.customer_segment

    out["segment"] = capo_appmonetization.types.customer_segment.serialize_json(
        value["segment"]
    )
    import capo_appmonetization.types.plan_recommendation_app_type

    out["appType"] = (
        capo_appmonetization.types.plan_recommendation_app_type.serialize_json(
            value["app_type"]
        )
    )
    if "value_kind" in value:
        import capo_appmonetization.types.value_kind

        out["valueKind"] = capo_appmonetization.types.value_kind.serialize_json(
            value["value_kind"]
        )
    import capo_appmonetization.types.billable_action_list

    out["actions"] = capo_appmonetization.types.billable_action_list.serialize_json(
        value["actions"]
    )
    if "hourly_rate" in value:
        out["hourlyRate"] = (
            "NaN"
            if value["hourly_rate"] != value["hourly_rate"]
            else "Infinity"
            if value["hourly_rate"] == float("inf")
            else "-Infinity"
            if value["hourly_rate"] == float("-inf")
            else value["hourly_rate"]
        )
    if "value_share" in value:
        out["valueShare"] = (
            "NaN"
            if value["value_share"] != value["value_share"]
            else "Infinity"
            if value["value_share"] == float("inf")
            else "-Infinity"
            if value["value_share"] == float("-inf")
            else value["value_share"]
        )
    if "features" in value:
        import capo_appmonetization.types.feature_scores

        out["features"] = capo_appmonetization.types.feature_scores.serialize_json(
            value["features"]
        )
    if "costs" in value:
        import capo_appmonetization.types.cost_inputs

        out["costs"] = capo_appmonetization.types.cost_inputs.serialize_json(
            value["costs"]
        )
    if "alternatives" in value:
        import capo_appmonetization.types.alternative_inputs

        out["alternatives"] = (
            capo_appmonetization.types.alternative_inputs.serialize_json(
                value["alternatives"]
            )
        )
    if "market" in value:
        import capo_appmonetization.types.market_inputs

        out["market"] = capo_appmonetization.types.market_inputs.serialize_json(
            value["market"]
        )
    if "plan_options" in value:
        import capo_appmonetization.types.plan_options

        out["planOptions"] = capo_appmonetization.types.plan_options.serialize_json(
            value["plan_options"]
        )
    if "context" in value:
        import capo_appmonetization.types.request_context

        out["context"] = capo_appmonetization.types.request_context.serialize_json(
            value["context"]
        )
    return out


def deserialize_json(data: dict) -> GetPlanRecommendationRequest:
    out: GetPlanRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("appName") is not None:
        out["app_name"] = data["appName"]
    if data.get("segment") is not None:
        import capo_appmonetization.types.customer_segment

        out["segment"] = capo_appmonetization.types.customer_segment.deserialize_json(
            data["segment"]
        )
    else:
        import typing

        out["segment"] = typing.cast(
            "capo_appmonetization.types.customer_segment.CustomerSegment", ""
        )
    if data.get("appType") is not None:
        import capo_appmonetization.types.plan_recommendation_app_type

        out["app_type"] = (
            capo_appmonetization.types.plan_recommendation_app_type.deserialize_json(
                data["appType"]
            )
        )
    else:
        import typing

        out["app_type"] = typing.cast(
            "capo_appmonetization.types.plan_recommendation_app_type.PlanRecommendationAppType",
            "",
        )
    if data.get("valueKind") is not None:
        import capo_appmonetization.types.value_kind

        out["value_kind"] = capo_appmonetization.types.value_kind.deserialize_json(
            data["valueKind"]
        )
    if data.get("actions") is not None:
        import capo_appmonetization.types.billable_action_list

        out["actions"] = (
            capo_appmonetization.types.billable_action_list.deserialize_json(
                data["actions"]
            )
        )
    else:
        out["actions"] = []
    if data.get("hourlyRate") is not None:
        out["hourly_rate"] = float(data["hourlyRate"])
    if data.get("valueShare") is not None:
        out["value_share"] = float(data["valueShare"])
    if data.get("features") is not None:
        import capo_appmonetization.types.feature_scores

        out["features"] = capo_appmonetization.types.feature_scores.deserialize_json(
            data["features"]
        )
    if data.get("costs") is not None:
        import capo_appmonetization.types.cost_inputs

        out["costs"] = capo_appmonetization.types.cost_inputs.deserialize_json(
            data["costs"]
        )
    if data.get("alternatives") is not None:
        import capo_appmonetization.types.alternative_inputs

        out["alternatives"] = (
            capo_appmonetization.types.alternative_inputs.deserialize_json(
                data["alternatives"]
            )
        )
    if data.get("market") is not None:
        import capo_appmonetization.types.market_inputs

        out["market"] = capo_appmonetization.types.market_inputs.deserialize_json(
            data["market"]
        )
    if data.get("planOptions") is not None:
        import capo_appmonetization.types.plan_options

        out["plan_options"] = capo_appmonetization.types.plan_options.deserialize_json(
            data["planOptions"]
        )
    if data.get("context") is not None:
        import capo_appmonetization.types.request_context

        out["context"] = capo_appmonetization.types.request_context.deserialize_json(
            data["context"]
        )
    return out


def redact_sensitive(value: GetPlanRecommendationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "actions" in value:
        import capo_appmonetization.types.billable_action_list

        out["actions"] = (
            capo_appmonetization.types.billable_action_list.redact_sensitive(
                value["actions"]
            )
        )
    if "hourly_rate" in value:
        out["hourly_rate"] = "*** Sensitive Data Redacted ***"
    if "value_share" in value:
        out["value_share"] = "*** Sensitive Data Redacted ***"
    if "features" in value:
        out["features"] = "*** Sensitive Data Redacted ***"
    if "costs" in value:
        import capo_appmonetization.types.cost_inputs

        out["costs"] = capo_appmonetization.types.cost_inputs.redact_sensitive(
            value["costs"]
        )
    if "alternatives" in value:
        import capo_appmonetization.types.alternative_inputs

        out["alternatives"] = (
            capo_appmonetization.types.alternative_inputs.redact_sensitive(
                value["alternatives"]
            )
        )
    if "market" in value:
        import capo_appmonetization.types.market_inputs

        out["market"] = capo_appmonetization.types.market_inputs.redact_sensitive(
            value["market"]
        )
    if "plan_options" in value:
        import capo_appmonetization.types.plan_options

        out["plan_options"] = capo_appmonetization.types.plan_options.redact_sensitive(
            value["plan_options"]
        )
    if "context" in value:
        out["context"] = "*** Sensitive Data Redacted ***"
    return out
