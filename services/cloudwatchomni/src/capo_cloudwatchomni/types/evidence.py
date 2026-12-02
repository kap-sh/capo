"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Evidence``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.evidence_details
    import capo_cloudwatchomni.types.evidence_measurement
    import capo_cloudwatchomni.types.evidence_source
    import capo_cloudwatchomni.types.telemetry_sample_list
    import capo_cloudwatchomni.types.top_contributor_list


class Evidence(TypedDict, closed=True):
    started_at: NotRequired["datetime.datetime"]
    """Start of the window these figures cover."""
    ended_at: NotRequired["datetime.datetime"]
    """End of the window these figures cover."""
    measurement: NotRequired[
        "capo_cloudwatchomni.types.evidence_measurement.EvidenceMeasurement"
    ]
    """What was measured in this window and how it compared to expectation."""
    detector: NotRequired["str"]
    """The rule that raised this occurrence. May differ between occurrences in the same episode."""
    source: NotRequired["capo_cloudwatchomni.types.evidence_source.EvidenceSource"]
    """What the figures were computed from."""
    sampled_fraction: NotRequired["float"]
    """The trace sampling rate: the share of the service's calls that its raw spans kept, measured over the last hour against a view that counts every call. When `source` is "raw", this is the lowest share measured against any of the service's views. When `source` names a view, it is the share measured against that view. Absent when the view it is measured against (for raw evidence, every view of the service) counted too few calls in the last hour. Present only on trace evidence."""
    top_contributors: NotRequired[
        "capo_cloudwatchomni.types.top_contributor_list.TopContributorList"
    ]
    """What accounted for the anomalous excess, by dimension."""
    omitted_contributors: NotRequired["int"]
    """Contributors with excess beyond those listed in topContributors."""
    telemetry_samples: NotRequired[
        "capo_cloudwatchomni.types.telemetry_sample_list.TelemetrySampleList"
    ]
    """Telemetry recorded in this window. May be absent on older occurrences even when the signal type produces samples, because the total retained per anomaly is bounded and the most recent occurrences are kept."""
    signal_details: NotRequired[
        "capo_cloudwatchomni.types.evidence_details.EvidenceDetails"
    ]
    """Fields specific to the signal type."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Evidence) -> dict:
    out: dict = {}
    if "started_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["startedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["started_at"]
        )
    if "ended_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["endedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["ended_at"]
        )
    if "measurement" in value:
        import capo_cloudwatchomni.types.evidence_measurement

        out["measurement"] = (
            capo_cloudwatchomni.types.evidence_measurement.serialize_cbor(
                value["measurement"]
            )
        )
    if "detector" in value:
        out["detector"] = value["detector"]
    if "source" in value:
        out["source"] = value["source"]
    if "sampled_fraction" in value:
        out["sampledFraction"] = value["sampled_fraction"]
    if "top_contributors" in value:
        import capo_cloudwatchomni.types.top_contributor_list

        out["topContributors"] = (
            capo_cloudwatchomni.types.top_contributor_list.serialize_cbor(
                value["top_contributors"]
            )
        )
    if "omitted_contributors" in value:
        out["omittedContributors"] = value["omitted_contributors"]
    if "telemetry_samples" in value:
        import capo_cloudwatchomni.types.telemetry_sample_list

        out["telemetrySamples"] = (
            capo_cloudwatchomni.types.telemetry_sample_list.serialize_cbor(
                value["telemetry_samples"]
            )
        )
    if "signal_details" in value:
        import capo_cloudwatchomni.types.evidence_details

        out["signalDetails"] = (
            capo_cloudwatchomni.types.evidence_details.serialize_cbor(
                value["signal_details"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> Evidence:
    out: Evidence = {}  # type: ignore[typeddict-item]
    if data.get("startedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["started_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["startedAt"]
            )
        )
    if data.get("endedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["ended_at"] = capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
            data["endedAt"]
        )
    if data.get("measurement") is not None:
        import capo_cloudwatchomni.types.evidence_measurement

        out["measurement"] = (
            capo_cloudwatchomni.types.evidence_measurement.deserialize_cbor(
                data["measurement"]
            )
        )
    if data.get("detector") is not None:
        out["detector"] = data["detector"]
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("sampledFraction") is not None:
        out["sampled_fraction"] = float(data["sampledFraction"])
    if data.get("topContributors") is not None:
        import capo_cloudwatchomni.types.top_contributor_list

        out["top_contributors"] = (
            capo_cloudwatchomni.types.top_contributor_list.deserialize_cbor(
                data["topContributors"]
            )
        )
    if data.get("omittedContributors") is not None:
        out["omitted_contributors"] = data["omittedContributors"]
    if data.get("telemetrySamples") is not None:
        import capo_cloudwatchomni.types.telemetry_sample_list

        out["telemetry_samples"] = (
            capo_cloudwatchomni.types.telemetry_sample_list.deserialize_cbor(
                data["telemetrySamples"]
            )
        )
    if data.get("signalDetails") is not None:
        import capo_cloudwatchomni.types.evidence_details

        out["signal_details"] = (
            capo_cloudwatchomni.types.evidence_details.deserialize_cbor(
                data["signalDetails"]
            )
        )
    return out
