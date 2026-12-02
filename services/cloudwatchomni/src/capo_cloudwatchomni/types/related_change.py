"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RelatedChange``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.observation_node
    import capo_cloudwatchomni.types.related_change_id
    import capo_cloudwatchomni.types.related_change_source
    import capo_cloudwatchomni.types.related_change_summary
    import capo_cloudwatchomni.types.related_change_type


class RelatedChange(TypedDict, closed=True):
    change_id: "capo_cloudwatchomni.types.related_change_id.RelatedChangeId"
    """The identifier of the change."""
    changed_at: "datetime.datetime"
    """When the change happened at its source."""
    type: "capo_cloudwatchomni.types.related_change_type.RelatedChangeType"
    """The kind of change."""
    source: "capo_cloudwatchomni.types.related_change_source.RelatedChangeSource"
    """The system that reported the change."""
    summary: "capo_cloudwatchomni.types.related_change_summary.RelatedChangeSummary"
    """One line on what the change did."""
    node: "capo_cloudwatchomni.types.observation_node.ObservationNode"
    """The node where the change happened, in the same shape as an affected node."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RelatedChange) -> dict:
    out: dict = {}
    out["changeId"] = value["change_id"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["changedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["changed_at"]
    )
    import capo_cloudwatchomni.types.related_change_type

    out["type"] = capo_cloudwatchomni.types.related_change_type.serialize_cbor(
        value["type"]
    )
    out["source"] = value["source"]
    out["summary"] = value["summary"]
    import capo_cloudwatchomni.types.observation_node

    out["node"] = capo_cloudwatchomni.types.observation_node.serialize_cbor(
        value["node"]
    )
    return out


def deserialize_cbor(data: dict) -> RelatedChange:
    out: RelatedChange = {}  # type: ignore[typeddict-item]
    if data.get("changeId") is not None:
        out["change_id"] = data["changeId"]
    else:
        out["change_id"] = ""
    if data.get("changedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["changed_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["changedAt"]
            )
        )
    else:
        import datetime

        out["changed_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("type") is not None:
        import capo_cloudwatchomni.types.related_change_type

        out["type"] = capo_cloudwatchomni.types.related_change_type.deserialize_cbor(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_cloudwatchomni.types.related_change_type.RelatedChangeType", ""
        )
    if data.get("source") is not None:
        out["source"] = data["source"]
    else:
        out["source"] = ""
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    else:
        out["summary"] = ""
    if data.get("node") is not None:
        import capo_cloudwatchomni.types.observation_node

        out["node"] = capo_cloudwatchomni.types.observation_node.deserialize_cbor(
            data["node"]
        )
    else:
        raise DeserializationError("RelatedChange.node required")
    return out


def redact_sensitive(value: RelatedChange) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "summary" in value:
        out["summary"] = "*** Sensitive Data Redacted ***"
    return out
