"""Generated from Smithy shape ``com.amazonaws.macie2#BucketStatisticsBySensitivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.sensitivity_aggregations


class BucketStatisticsBySensitivity(TypedDict, closed=True):
    classification_error: NotRequired[
        "capo_macie2.types.sensitivity_aggregations.SensitivityAggregations"
    ]
    """<p>The aggregated statistical data for all buckets that have a sensitivity score of -1.</p>"""
    not_classified: NotRequired[
        "capo_macie2.types.sensitivity_aggregations.SensitivityAggregations"
    ]
    """<p>The aggregated statistical data for all buckets that have a sensitivity score of 50.</p>"""
    not_sensitive: NotRequired[
        "capo_macie2.types.sensitivity_aggregations.SensitivityAggregations"
    ]
    """<p>The aggregated statistical data for all buckets that have a sensitivity score of 1-49.</p>"""
    sensitive: NotRequired[
        "capo_macie2.types.sensitivity_aggregations.SensitivityAggregations"
    ]
    """<p>The aggregated statistical data for all buckets that have a sensitivity score of 51-100.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketStatisticsBySensitivity:
    out: BucketStatisticsBySensitivity = {}  # type: ignore[typeddict-item]
    if data.get("classificationError") is not None:
        import capo_macie2.types.sensitivity_aggregations

        out["classification_error"] = (
            capo_macie2.types.sensitivity_aggregations._deserialize_json(
                data["classificationError"]
            )
        )
    if data.get("notClassified") is not None:
        import capo_macie2.types.sensitivity_aggregations

        out["not_classified"] = (
            capo_macie2.types.sensitivity_aggregations._deserialize_json(
                data["notClassified"]
            )
        )
    if data.get("notSensitive") is not None:
        import capo_macie2.types.sensitivity_aggregations

        out["not_sensitive"] = (
            capo_macie2.types.sensitivity_aggregations._deserialize_json(
                data["notSensitive"]
            )
        )
    if data.get("sensitive") is not None:
        import capo_macie2.types.sensitivity_aggregations

        out["sensitive"] = capo_macie2.types.sensitivity_aggregations._deserialize_json(
            data["sensitive"]
        )
    return out
