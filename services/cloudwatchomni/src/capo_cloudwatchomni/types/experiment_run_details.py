"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.batch_evaluation_progress
    import capo_cloudwatchomni.types.control_source
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.detail_text
    import capo_cloudwatchomni.types.evaluator_metric_list
    import capo_cloudwatchomni.types.experiment_case_summary
    import capo_cloudwatchomni.types.experiment_evaluator_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_producer
    import capo_cloudwatchomni.types.experiment_rule
    import capo_cloudwatchomni.types.experiment_run_dataset
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.experiment_run_source
    import capo_cloudwatchomni.types.experiment_run_status
    import capo_cloudwatchomni.types.experiment_run_status_reason
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.run_role
    import capo_cloudwatchomni.types.run_trace_stats
    import capo_cloudwatchomni.types.target_config
    import capo_cloudwatchomni.types.verdict
    import capo_cloudwatchomni.types.verdict_check_list
    import capo_cloudwatchomni.types.verdict_reason_code


class ExperimentRunDetails(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment the run belongs to."""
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
    status_detail: NotRequired["capo_cloudwatchomni.types.detail_text.DetailText"]
    """Additional detail about the status: the StopExperimentRun detail, or for RUNNER_FAILED, the AgentCore error details as one string of up to 1,000 characters."""
    producer: NotRequired[
        "capo_cloudwatchomni.types.experiment_producer.ExperimentProducer"
    ]
    """The producer that reports the run. Reported runs only."""
    producer_principal: "str"
    """The IAM principal that started the run, without the session name."""
    target: "capo_cloudwatchomni.types.target_config.TargetConfig"
    """The version of the experiment's target that the run tested, as given when the run was started or created."""
    control: NotRequired["capo_cloudwatchomni.types.control_source.ControlSource"]
    """What the run is compared against, as given."""
    control_run_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    ]
    """The ID of the run this run is compared with, resolved when the run starts: either the live control run or the earlier run."""
    role: "capo_cloudwatchomni.types.run_role.RunRole"
    """The role of the run: TARGET, or CONTROL for a live control run."""
    target_run_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    ]
    """For a CONTROL run, the ID of the run it is the control for."""
    dataset: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset"
    ]
    """The dataset the run tested."""
    evaluators: NotRequired[
        "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList"
    ]
    """The evaluators the run is scored with, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs."""
    rule: NotRequired["capo_cloudwatchomni.types.experiment_rule.ExperimentRule"]
    """The rule the run is checked against, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when the run has no rule, in which case the run has no verdict."""
    metadata: NotRequired["capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"]
    """Key-value facts about what the run tested, as given when the run was created."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """The description of the run, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when none was given."""
    trace_stats: NotRequired["capo_cloudwatchomni.types.run_trace_stats.RunTraceStats"]
    """Statistics from the agent's spans for the run, read after the run ended. Present once collection has started, which happens for a run that ends while its experiment has collectTraceStats enabled. Absent otherwise, including while the run is open."""
    batch_evaluation: NotRequired[
        "capo_cloudwatchomni.types.batch_evaluation_progress.BatchEvaluationProgress"
    ]
    """The progress of the hosted run's batch evaluation. Hosted runs only."""
    summary: NotRequired[
        "capo_cloudwatchomni.types.experiment_case_summary.ExperimentCaseSummary"
    ]
    """Case counts and rates for the run. Updated live for reported runs; for hosted runs, filled in when the AgentCore batch evaluation finishes."""
    metrics: NotRequired[
        "capo_cloudwatchomni.types.evaluator_metric_list.EvaluatorMetricList"
    ]
    """Statistics for each of the run's evaluators."""
    case_records_written: NotRequired["int"]
    """The number of case records written, across every attempt and revision."""
    verdict: NotRequired["capo_cloudwatchomni.types.verdict.Verdict"]
    """The verdict of the run. Present only for runs with a rule, once the run has ended."""
    verdict_reason_code: NotRequired[
        "capo_cloudwatchomni.types.verdict_reason_code.VerdictReasonCode"
    ]
    """The reason for the run's verdict."""
    verdict_reason: NotRequired["str"]
    """A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)"."""
    checks: NotRequired["capo_cloudwatchomni.types.verdict_check_list.VerdictCheckList"]
    """The result of checking each of the rule's gates."""
    created_at: "datetime.datetime"
    """The time when the run was created."""
    started_at: NotRequired["datetime.datetime"]
    """The time when the run started. For reported runs, the declared run.startedAt, or createdAt if none was declared. For hosted runs, the time when the batch evaluation was created."""
    completed_at: NotRequired["datetime.datetime"]
    """The time when the run ended."""
    updated_at: "datetime.datetime"
    """The time when the run was last updated."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunDetails) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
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
    if "status_detail" in value:
        out["statusDetail"] = value["status_detail"]
    if "producer" in value:
        import capo_cloudwatchomni.types.experiment_producer

        out["producer"] = capo_cloudwatchomni.types.experiment_producer.serialize_cbor(
            value["producer"]
        )
    out["producerPrincipal"] = value["producer_principal"]
    import capo_cloudwatchomni.types.target_config

    out["target"] = capo_cloudwatchomni.types.target_config.serialize_cbor(
        value["target"]
    )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.serialize_cbor(
            value["control"]
        )
    if "control_run_id" in value:
        out["controlRunId"] = value["control_run_id"]
    import capo_cloudwatchomni.types.run_role

    out["role"] = capo_cloudwatchomni.types.run_role.serialize_cbor(value["role"])
    if "target_run_id" in value:
        out["targetRunId"] = value["target_run_id"]
    if "dataset" in value:
        import capo_cloudwatchomni.types.experiment_run_dataset

        out["dataset"] = (
            capo_cloudwatchomni.types.experiment_run_dataset.serialize_cbor(
                value["dataset"]
            )
        )
    if "evaluators" in value:
        import capo_cloudwatchomni.types.experiment_evaluator_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.experiment_evaluator_list.serialize_cbor(
                value["evaluators"]
            )
        )
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.serialize_cbor(
            value["rule"]
        )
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
    if "batch_evaluation" in value:
        import capo_cloudwatchomni.types.batch_evaluation_progress

        out["batchEvaluation"] = (
            capo_cloudwatchomni.types.batch_evaluation_progress.serialize_cbor(
                value["batch_evaluation"]
            )
        )
    if "summary" in value:
        import capo_cloudwatchomni.types.experiment_case_summary

        out["summary"] = (
            capo_cloudwatchomni.types.experiment_case_summary.serialize_cbor(
                value["summary"]
            )
        )
    if "metrics" in value:
        import capo_cloudwatchomni.types.evaluator_metric_list

        out["metrics"] = capo_cloudwatchomni.types.evaluator_metric_list.serialize_cbor(
            value["metrics"]
        )
    if "case_records_written" in value:
        out["caseRecordsWritten"] = value["case_records_written"]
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
    if "checks" in value:
        import capo_cloudwatchomni.types.verdict_check_list

        out["checks"] = capo_cloudwatchomni.types.verdict_check_list.serialize_cbor(
            value["checks"]
        )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "started_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["startedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["started_at"]
        )
    if "completed_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["completedAt"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["completed_at"]
            )
        )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> ExperimentRunDetails:
    out: ExperimentRunDetails = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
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
    if data.get("statusDetail") is not None:
        out["status_detail"] = data["statusDetail"]
    if data.get("producer") is not None:
        import capo_cloudwatchomni.types.experiment_producer

        out["producer"] = (
            capo_cloudwatchomni.types.experiment_producer.deserialize_cbor(
                data["producer"]
            )
        )
    if data.get("producerPrincipal") is not None:
        out["producer_principal"] = data["producerPrincipal"]
    else:
        out["producer_principal"] = ""
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.deserialize_cbor(
            data["target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("control") is not None:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.deserialize_cbor(
            data["control"]
        )
    if data.get("controlRunId") is not None:
        out["control_run_id"] = data["controlRunId"]
    if data.get("role") is not None:
        import capo_cloudwatchomni.types.run_role

        out["role"] = capo_cloudwatchomni.types.run_role.deserialize_cbor(data["role"])
    else:
        import typing

        out["role"] = typing.cast("capo_cloudwatchomni.types.run_role.RunRole", "")
    if data.get("targetRunId") is not None:
        out["target_run_id"] = data["targetRunId"]
    if data.get("dataset") is not None:
        import capo_cloudwatchomni.types.experiment_run_dataset

        out["dataset"] = (
            capo_cloudwatchomni.types.experiment_run_dataset.deserialize_cbor(
                data["dataset"]
            )
        )
    if data.get("evaluators") is not None:
        import capo_cloudwatchomni.types.experiment_evaluator_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.experiment_evaluator_list.deserialize_cbor(
                data["evaluators"]
            )
        )
    if data.get("rule") is not None:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.deserialize_cbor(
            data["rule"]
        )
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
    if data.get("batchEvaluation") is not None:
        import capo_cloudwatchomni.types.batch_evaluation_progress

        out["batch_evaluation"] = (
            capo_cloudwatchomni.types.batch_evaluation_progress.deserialize_cbor(
                data["batchEvaluation"]
            )
        )
    if data.get("summary") is not None:
        import capo_cloudwatchomni.types.experiment_case_summary

        out["summary"] = (
            capo_cloudwatchomni.types.experiment_case_summary.deserialize_cbor(
                data["summary"]
            )
        )
    if data.get("metrics") is not None:
        import capo_cloudwatchomni.types.evaluator_metric_list

        out["metrics"] = (
            capo_cloudwatchomni.types.evaluator_metric_list.deserialize_cbor(
                data["metrics"]
            )
        )
    if data.get("caseRecordsWritten") is not None:
        out["case_records_written"] = data["caseRecordsWritten"]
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
    if data.get("checks") is not None:
        import capo_cloudwatchomni.types.verdict_check_list

        out["checks"] = capo_cloudwatchomni.types.verdict_check_list.deserialize_cbor(
            data["checks"]
        )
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
    if data.get("startedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["started_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["startedAt"]
            )
        )
    if data.get("completedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["completed_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["completedAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: ExperimentRunDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "status_detail" in value:
        out["status_detail"] = "*** Sensitive Data Redacted ***"
    if "target" in value:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.redact_sensitive(
            value["target"]
        )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.redact_sensitive(
            value["control"]
        )
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.redact_sensitive(
            value["rule"]
        )
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.redact_sensitive(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
