"""Generated from Smithy shape ``com.amazonaws.appmonetization#Comparable``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.alternative_quality
    import capo_appmonetization.types.comparable_mechanism
    import capo_appmonetization.types.comparable_name
    import capo_appmonetization.types.comparable_url
    import capo_appmonetization.types.cost_amount
    import capo_appmonetization.types.feature_score_map
    import capo_appmonetization.types.non_negative_quantity
    import capo_appmonetization.types.price


class Comparable(TypedDict, closed=True):
    name: NotRequired["capo_appmonetization.types.comparable_name.ComparableName"]
    """Short name of the comparable app. Absent: the host of `url`, lowercased, without a leading `www.`; when two comparables get the same name, the later ones get ` (2)`, ` (3)`."""
    url: "capo_appmonetization.types.comparable_url.ComparableUrl"
    """The public pricing page the price was read from."""
    mechanism: "capo_appmonetization.types.comparable_mechanism.ComparableMechanism"
    """How the comparable charges."""
    price: "capo_appmonetization.types.price.Price"
    """Its price: per month for PAID_SUB, per use for PER_REQUEST, 0 for FREE_CAPPED and FREEMIUM, the one-time price for ONE_TIME. USD only: another currencyCode is rejected."""
    cap: NotRequired[
        "capo_appmonetization.types.non_negative_quantity.NonNegativeQuantity"
    ]
    """Monthly usage cap of the free tier, for FREE_CAPPED and FREEMIUM. A free tier without a cap is not used."""
    included_units: NotRequired[
        "capo_appmonetization.types.non_negative_quantity.NonNegativeQuantity"
    ]
    """For PAID_SUB: units of this app's billable action the plan includes per month. With `overageRate`, a customer pays the plan price plus overage at their own usage; without it, the plan stops at this allowance. Absent: the plan price covers any usage."""
    overage_rate: NotRequired["capo_appmonetization.types.cost_amount.CostAmount"]
    """For PAID_SUB with `includedUnits`: price per unit past the allowance, in USD. Absent: the plan stops at `includedUnits` (no overage)."""
    quality: NotRequired[
        "capo_appmonetization.types.alternative_quality.AlternativeQuality"
    ]
    """How good it is compared with this app, where this app is 1."""
    features: NotRequired[
        "capo_appmonetization.types.feature_score_map.FeatureScoreMap"
    ]
    """Its scores on the characteristics in `features`, instead of `quality`. Required when `quality` is absent."""


# --- restJson1 ser/de ---
def serialize_json(value: Comparable) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    out["url"] = value["url"]
    import capo_appmonetization.types.comparable_mechanism

    out["mechanism"] = capo_appmonetization.types.comparable_mechanism.serialize_json(
        value["mechanism"]
    )
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    if "cap" in value:
        out["cap"] = (
            "NaN"
            if value["cap"] != value["cap"]
            else "Infinity"
            if value["cap"] == float("inf")
            else "-Infinity"
            if value["cap"] == float("-inf")
            else value["cap"]
        )
    if "included_units" in value:
        out["includedUnits"] = (
            "NaN"
            if value["included_units"] != value["included_units"]
            else "Infinity"
            if value["included_units"] == float("inf")
            else "-Infinity"
            if value["included_units"] == float("-inf")
            else value["included_units"]
        )
    if "overage_rate" in value:
        out["overageRate"] = (
            "NaN"
            if value["overage_rate"] != value["overage_rate"]
            else "Infinity"
            if value["overage_rate"] == float("inf")
            else "-Infinity"
            if value["overage_rate"] == float("-inf")
            else value["overage_rate"]
        )
    if "quality" in value:
        out["quality"] = (
            "NaN"
            if value["quality"] != value["quality"]
            else "Infinity"
            if value["quality"] == float("inf")
            else "-Infinity"
            if value["quality"] == float("-inf")
            else value["quality"]
        )
    if "features" in value:
        import capo_appmonetization.types.feature_score_map

        out["features"] = capo_appmonetization.types.feature_score_map.serialize_json(
            value["features"]
        )
    return out


def deserialize_json(data: dict) -> Comparable:
    out: Comparable = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    if data.get("mechanism") is not None:
        import capo_appmonetization.types.comparable_mechanism

        out["mechanism"] = (
            capo_appmonetization.types.comparable_mechanism.deserialize_json(
                data["mechanism"]
            )
        )
    else:
        import typing

        out["mechanism"] = typing.cast(
            "capo_appmonetization.types.comparable_mechanism.ComparableMechanism", ""
        )
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("Comparable.price required")
    if data.get("cap") is not None:
        out["cap"] = float(data["cap"])
    if data.get("includedUnits") is not None:
        out["included_units"] = float(data["includedUnits"])
    if data.get("overageRate") is not None:
        out["overage_rate"] = float(data["overageRate"])
    if data.get("quality") is not None:
        out["quality"] = float(data["quality"])
    if data.get("features") is not None:
        import capo_appmonetization.types.feature_score_map

        out["features"] = capo_appmonetization.types.feature_score_map.deserialize_json(
            data["features"]
        )
    return out
