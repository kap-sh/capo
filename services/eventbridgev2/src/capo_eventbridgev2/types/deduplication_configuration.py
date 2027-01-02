"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#DeduplicationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.deduplication_type


class DeduplicationConfiguration(TypedDict, closed=True):
    deduplication_type: "capo_eventbridgev2.types.deduplication_type.DeduplicationType"
    """<p>How duplicate events are detected: by a hash of the event content (CONTENT_BASED). To deduplicate by a caller-supplied token instead, omit DeduplicationConfiguration and set DeduplicationId on each entry.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeduplicationConfiguration) -> dict:
    out: dict = {}
    import capo_eventbridgev2.types.deduplication_type

    out["DeduplicationType"] = (
        capo_eventbridgev2.types.deduplication_type._serialize_cbor(
            value["deduplication_type"]
        )
    )
    return out


def _deserialize_cbor(data: dict) -> DeduplicationConfiguration:
    out: DeduplicationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DeduplicationType") is not None:
        import capo_eventbridgev2.types.deduplication_type

        out["deduplication_type"] = (
            capo_eventbridgev2.types.deduplication_type._deserialize_cbor(
                data["DeduplicationType"]
            )
        )
    else:
        import typing

        out["deduplication_type"] = typing.cast(
            "capo_eventbridgev2.types.deduplication_type.DeduplicationType", ""
        )
    return out
