"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.dataset_source_type
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.experiment_run_source
    import capo_cloudwatchomni.types.experiment_run_status
    import capo_cloudwatchomni.types.experiment_run_status_reason
    import capo_cloudwatchomni.types.producer_kind
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.run_role
    import capo_cloudwatchomni.types.run_trace_stats
    import capo_cloudwatchomni.types.verdict
    import capo_cloudwatchomni.types.verdict_reason_code


class ExperimentRunSummary(TypedDict, closed=True):
    run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    """The ID of the run."""
    source: "capo_cloudwatchomni.types.experiment_run_source.ExperimentRunSource"
    """Whether the run is reported by the caller's code or hosted by the service."""
    status: "capo_cloudwatchomni.types.experiment_run_status.ExperimentRunStatus"
    """The status of the run."""
    status_reason: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_status_reason.ExperimentRunStatusReason"
    ]
    """Why the run did not finish. Present when status is DID_NOT_FINISH."""
    producer_kind: NotRequired["capo_cloudwatchomni.types.producer_kind.ProducerKind"]
    """The kind of producer that reports the run. Reported runs only."""
    target_version: NotRequired["str"]
    """The version of the run's target."""
    dataset_source: NotRequired[
        "capo_cloudwatchomni.types.dataset_source_type.DatasetSourceType"
    ]
    """The source of the run's dataset. FILE and OTHER datasets might have only a name, without an ID."""
    dataset_id: NotRequired["str"]
    """The ID of the run's dataset."""
    dataset_name: NotRequired["str"]
    """The name of the run's dataset."""
    dataset_version: NotRequired["str"]
    """The version of the run's dataset."""
    rule_name: NotRequired["str"]
    """The name of the run's rule."""
    rule_content_hash: NotRequired["str"]
    """The contentHash of the run's rule. Runs with equal hashes have the same case criteria and gates."""
    metadata: NotRequired["capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"]
    """Key-value facts about what the run tested."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """The description of the run."""
    trace_stats: NotRequired["capo_cloudwatchomni.types.run_trace_stats.RunTraceStats"]
    """The trace stats of the run. Absent on an experiment's latestRun."""
    verdict: NotRequired["capo_cloudwatchomni.types.verdict.Verdict"]
    """The verdict of the run. Present only for runs with a rule, once the run has ended."""
    verdict_reason_code: NotRequired[
        "capo_cloudwatchomni.types.verdict_reason_code.VerdictReasonCode"
    ]
    """The reason for the run's verdict."""
    verdict_reason: NotRequired["str"]
    """A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)"."""
    pass_rate: NotRequired["float"]
    """The share of the run's cases that passed, from 0 to 1. Runs with a rule only."""
    control_pass_rate: NotRequired["float"]
    """The control's pass rate under this run's caseCriteria, set when the run ends."""
    role: "capo_cloudwatchomni.types.run_role.RunRole"
    """The role of the run: TARGET, or CONTROL for a live control run."""
    control_run_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    ]
    """The ID of the run this run is compared with."""
    cases_total: NotRequired["int"]
    """The total number of cases in the run."""
    passed: NotRequired["int"]
    """The number of cases that passed."""
    created_at: "datetime.datetime"
    """The time when the run was created."""
    completed_at: NotRequired["datetime.datetime"]
    """The time when the run ended."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunSummary) -> dict:
    out: dict = {}
    out["runId"] = value["run_id"]
    import capo_cloudwatchomni.types.experiment_run_source

    out["source"] = capo_cloudwatchomni.types.experiment_run_source.serialize_cbor(
        value["source"]
    )
    import capo_cloudwatchomni.types.experiment_run_status

    out["status"] = capo_cloudwatchomni.types.experiment_run_status.serialize_cbor(
        value["status"]
    )
    if "status_reason" in value:
        import capo_cloudwatchomni.types.experiment_run_status_reason

        out["statusReason"] = (
            capo_cloudwatchomni.types.experiment_run_status_reason.serialize_cbor(
                value["status_reason"]
            )
        )
    if "producer_kind" in value:
        import capo_cloudwatchomni.types.producer_kind

        out["producerKind"] = capo_cloudwatchomni.types.producer_kind.serialize_cbor(
            value["producer_kind"]
        )
    if "target_version" in value:
        out["targetVersion"] = value["target_version"]
    if "dataset_source" in value:
        import capo_cloudwatchomni.types.dataset_source_type

        out["datasetSource"] = (
            capo_cloudwatchomni.types.dataset_source_type.serialize_cbor(
                value["dataset_source"]
            )
        )
    if "dataset_id" in value:
        out["datasetId"] = value["dataset_id"]
    if "dataset_name" in value:
        out["datasetName"] = value["dataset_name"]
    if "dataset_version" in value:
        out["datasetVersion"] = value["dataset_version"]
    if "rule_name" in value:
        out["ruleName"] = value["rule_name"]
    if "rule_content_hash" in value:
        out["ruleContentHash"] = value["rule_content_hash"]
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.serialize_cbor(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "trace_stats" in value:
        import capo_cloudwatchomni.types.run_trace_stats

        out["traceStats"] = capo_cloudwatchomni.types.run_trace_stats.serialize_cbor(
            value["trace_stats"]
        )
    if "verdict" in value:
        import capo_cloudwatchomni.types.verdict

        out["verdict"] = capo_cloudwatchomni.types.verdict.serialize_cbor(
            value["verdict"]
        )
    if "verdict_reason_code" in value:
        import capo_cloudwatchomni.types.verdict_reason_code

        out["verdictReasonCode"] = (
            capo_cloudwatchomni.types.verdict_reason_code.serialize_cbor(
                value["verdict_reason_code"]
            )
        )
    if "verdict_reason" in value:
        out["verdictReason"] = value["verdict_reason"]
    if "pass_rate" in value:
        out["passRate"] = value["pass_rate"]
    if "control_pass_rate" in value:
        out["controlPassRate"] = value["control_pass_rate"]
    import capo_cloudwatchomni.types.run_role

    out["role"] = capo_cloudwatchomni.types.run_role.serialize_cbor(value["role"])
    if "control_run_id" in value:
        out["controlRunId"] = value["control_run_id"]
    if "cases_total" in value:
        out["casesTotal"] = value["cases_total"]
    if "passed" in value:
        out["passed"] = value["passed"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "completed_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["completedAt"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["completed_at"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ExperimentRunSummary:
    out: ExperimentRunSummary = {}  # type: ignore[typeddict-item]
    if data.get("runId") is not None:
        out["run_id"] = data["runId"]
    else:
        out["run_id"] = ""
    if data.get("source") is not None:
        import capo_cloudwatchomni.types.experiment_run_source

        out["source"] = (
            capo_cloudwatchomni.types.experiment_run_source.deserialize_cbor(
                data["source"]
            )
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_cloudwatchomni.types.experiment_run_source.ExperimentRunSource", ""
        )
    if data.get("status") is not None:
        import capo_cloudwatchomni.types.experiment_run_status

        out["status"] = (
            capo_cloudwatchomni.types.experiment_run_status.deserialize_cbor(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_cloudwatchomni.types.experiment_run_status.ExperimentRunStatus", ""
        )
    if data.get("statusReason") is not None:
        import capo_cloudwatchomni.types.experiment_run_status_reason

        out["status_reason"] = (
            capo_cloudwatchomni.types.experiment_run_status_reason.deserialize_cbor(
                data["statusReason"]
            )
        )
    if data.get("producerKind") is not None:
        import capo_cloudwatchomni.types.producer_kind

        out["producer_kind"] = capo_cloudwatchomni.types.producer_kind.deserialize_cbor(
            data["producerKind"]
        )
    if data.get("targetVersion") is not None:
        out["target_version"] = data["targetVersion"]
    if data.get("datasetSource") is not None:
        import capo_cloudwatchomni.types.dataset_source_type

        out["dataset_source"] = (
            capo_cloudwatchomni.types.dataset_source_type.deserialize_cbor(
                data["datasetSource"]
            )
        )
    if data.get("datasetId") is not None:
        out["dataset_id"] = data["datasetId"]
    if data.get("datasetName") is not None:
        out["dataset_name"] = data["datasetName"]
    if data.get("datasetVersion") is not None:
        out["dataset_version"] = data["datasetVersion"]
    if data.get("ruleName") is not None:
        out["rule_name"] = data["ruleName"]
    if data.get("ruleContentHash") is not None:
        out["rule_content_hash"] = data["ruleContentHash"]
    if data.get("metadata") is not None:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.deserialize_cbor(
            data["metadata"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("traceStats") is not None:
        import capo_cloudwatchomni.types.run_trace_stats

        out["trace_stats"] = capo_cloudwatchomni.types.run_trace_stats.deserialize_cbor(
            data["traceStats"]
        )
    if data.get("verdict") is not None:
        import capo_cloudwatchomni.types.verdict

        out["verdict"] = capo_cloudwatchomni.types.verdict.deserialize_cbor(
            data["verdict"]
        )
    if data.get("verdictReasonCode") is not None:
        import capo_cloudwatchomni.types.verdict_reason_code

        out["verdict_reason_code"] = (
            capo_cloudwatchomni.types.verdict_reason_code.deserialize_cbor(
                data["verdictReasonCode"]
            )
        )
    if data.get("verdictReason") is not None:
        out["verdict_reason"] = data["verdictReason"]
    if data.get("passRate") is not None:
        out["pass_rate"] = float(data["passRate"])
    if data.get("controlPassRate") is not None:
        out["control_pass_rate"] = float(data["controlPassRate"])
    if data.get("role") is not None:
        import capo_cloudwatchomni.types.run_role

        out["role"] = capo_cloudwatchomni.types.run_role.deserialize_cbor(data["role"])
    else:
        import typing

        out["role"] = typing.cast("capo_cloudwatchomni.types.run_role.RunRole", "")
    if data.get("controlRunId") is not None:
        out["control_run_id"] = data["controlRunId"]
    if data.get("casesTotal") is not None:
        out["cases_total"] = data["casesTotal"]
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("completedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["completed_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["completedAt"]
            )
        )
    return out


def redact_sensitive(value: ExperimentRunSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.redact_sensitive(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
