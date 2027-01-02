"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#KeyFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.key_filter_key
    import capo_cloudwatchomni.types.key_filter_values


class KeyFilter(TypedDict, closed=True):
    key: "capo_cloudwatchomni.types.key_filter_key.KeyFilterKey"
    """The tag or attribute key to filter on."""
    values: NotRequired["capo_cloudwatchomni.types.key_filter_values.KeyFilterValues"]
    """The values to match for this key, OR'ed together. Each supports exact, negation (!value), and wildcard (*value*, value*, *value) syntax."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: KeyFilter) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    if "values" in value:
        import capo_cloudwatchomni.types.key_filter_values

        out["values"] = capo_cloudwatchomni.types.key_filter_values._serialize_cbor(
            value["values"]
        )
    return out
