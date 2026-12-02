"""Generated from Smithy shape ``com.amazonaws.appmonetization#EvaluatedPlanPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.fraction
    import capo_appmonetization.types.price
    import capo_appmonetization.types.recommendation_verdict
    import capo_appmonetization.types.recommended_credit_pack_list
    import capo_appmonetization.types.recommended_plan_code
    import capo_appmonetization.types.recommended_plan_list
    import capo_appmonetization.types.signed_usd_amount


class EvaluatedPlanPrice(TypedDict, closed=True):
    plan_code: "capo_appmonetization.types.recommended_plan_code.RecommendedPlanCode"
    """The plan code this price was evaluated for."""
    price: "capo_appmonetization.types.price.Price"
    """The price evaluated: for `pay_as_you_go` with an `actionName` in the request, that action's rate."""
    monthly_profit: "capo_appmonetization.types.signed_usd_amount.SignedUsdAmount"
    """Modeled monthly profit at this price, which can be negative."""
    paid_share: "capo_appmonetization.types.fraction.Fraction"
    """Modeled share of potential customers who pay, to 2 decimal places."""
    verdict: "capo_appmonetization.types.recommendation_verdict.RecommendationVerdict"
    """Viability verdict at this price."""
    plans: NotRequired[
        "capo_appmonetization.types.recommended_plan_list.RecommendedPlanList"
    ]
    """The recommended plans rebuilt at this price by the same rules, in the same form as the response's `plans`: a `pro` price sets Pro's overage rates and the annual plan, and a `pay_as_you_go` rate sets that action's rate. At the recommended price, equal to `plans`."""
    credit_packs: NotRequired[
        "capo_appmonetization.types.recommended_credit_pack_list.RecommendedCreditPackList"
    ]
    """The credit packs at this price, in the same form as the response's `creditPacks`. At the recommended price, equal to `creditPacks`."""


# --- restJson1 ser/de ---
def serialize_json(value: EvaluatedPlanPrice) -> dict:
    out: dict = {}
    out["planCode"] = value["plan_code"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    out["monthlyProfit"] = value["monthly_profit"]
    out["paidShare"] = (
        "NaN"
        if value["paid_share"] != value["paid_share"]
        else "Infinity"
        if value["paid_share"] == float("inf")
        else "-Infinity"
        if value["paid_share"] == float("-inf")
        else value["paid_share"]
    )
    import capo_appmonetization.types.recommendation_verdict

    out["verdict"] = capo_appmonetization.types.recommendation_verdict.serialize_json(
        value["verdict"]
    )
    if "plans" in value:
        import capo_appmonetization.types.recommended_plan_list

        out["plans"] = capo_appmonetization.types.recommended_plan_list.serialize_json(
            value["plans"]
        )
    if "credit_packs" in value:
        import capo_appmonetization.types.recommended_credit_pack_list

        out["creditPacks"] = (
            capo_appmonetization.types.recommended_credit_pack_list.serialize_json(
                value["credit_packs"]
            )
        )
    return out


def deserialize_json(data: dict) -> EvaluatedPlanPrice:
    out: EvaluatedPlanPrice = {}  # type: ignore[typeddict-item]
    if data.get("planCode") is not None:
        out["plan_code"] = data["planCode"]
    else:
        out["plan_code"] = ""
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("EvaluatedPlanPrice.price required")
    if data.get("monthlyProfit") is not None:
        out["monthly_profit"] = data["monthlyProfit"]
    else:
        out["monthly_profit"] = ""
    if data.get("paidShare") is not None:
        out["paid_share"] = float(data["paidShare"])
    else:
        out["paid_share"] = 0.0
    if data.get("verdict") is not None:
        import capo_appmonetization.types.recommendation_verdict

        out["verdict"] = (
            capo_appmonetization.types.recommendation_verdict.deserialize_json(
                data["verdict"]
            )
        )
    else:
        import typing

        out["verdict"] = typing.cast(
            "capo_appmonetization.types.recommendation_verdict.RecommendationVerdict",
            "",
        )
    if data.get("plans") is not None:
        import capo_appmonetization.types.recommended_plan_list

        out["plans"] = (
            capo_appmonetization.types.recommended_plan_list.deserialize_json(
                data["plans"]
            )
        )
    if data.get("creditPacks") is not None:
        import capo_appmonetization.types.recommended_credit_pack_list

        out["credit_packs"] = (
            capo_appmonetization.types.recommended_credit_pack_list.deserialize_json(
                data["creditPacks"]
            )
        )
    return out
