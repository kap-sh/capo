"""Generated from Smithy shape ``com.amazonaws.partnercentralrevenuemeasurement#ContextFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_revenue_measurement.types.context_filter_value_list
    import capo_partnercentral_revenue_measurement.types.context_key


class ContextFilter(TypedDict, closed=True):
    key: "capo_partnercentral_revenue_measurement.types.context_key.ContextKey"
    """<p>The context key to filter on.</p>"""
    values: NotRequired[
        "capo_partnercentral_revenue_measurement.types.context_filter_value_list.ContextFilterValueList"
    ]
    """<p>Matches when the stored value equals any of these values. When omitted, matches when the key is present.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContextFilter) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    if "values" in value:
        import capo_partnercentral_revenue_measurement.types.context_filter_value_list

        out["Values"] = (
            capo_partnercentral_revenue_measurement.types.context_filter_value_list._serialize_cbor(
                value["values"]
            )
        )
    return out
