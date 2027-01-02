"""Generated from Smithy shape ``com.amazonaws.detective#Indicator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.indicator_detail
    import capo_detective.types.indicator_type


class Indicator(TypedDict, closed=True):
    indicator_type: NotRequired["capo_detective.types.indicator_type.IndicatorType"]
    """<p>The type of indicator. </p>"""
    indicator_detail: NotRequired[
        "capo_detective.types.indicator_detail.IndicatorDetail"
    ]
    """<p>Details about the indicators of compromise that are used to determine if a resource is involved in a security incident. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Indicator:
    out: Indicator = {}  # type: ignore[typeddict-item]
    if data.get("IndicatorType") is not None:
        import capo_detective.types.indicator_type

        out["indicator_type"] = capo_detective.types.indicator_type._deserialize_json(
            data["IndicatorType"]
        )
    if data.get("IndicatorDetail") is not None:
        import capo_detective.types.indicator_detail

        out["indicator_detail"] = (
            capo_detective.types.indicator_detail._deserialize_json(
                data["IndicatorDetail"]
            )
        )
    return out
