"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRule``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_criterion_list
    import capo_cloudwatchomni.types.rule_source
    import capo_cloudwatchomni.types.run_gate_list


class ExperimentRule(TypedDict, closed=True):
    source: "capo_cloudwatchomni.types.rule_source.RuleSource"
    """The origin of the rule. Informational only; it does not change how the rule is applied."""
    name: NotRequired["str"]
    """The name of the rule, from 1 to 256 characters."""
    case_criteria: NotRequired[
        "capo_cloudwatchomni.types.case_criterion_list.CaseCriterionList"
    ]
    """The conditions each case must meet to pass, up to 20. May be empty when the rule gates only on run-level metrics."""
    gates: "capo_cloudwatchomni.types.run_gate_list.RunGateList"
    """The run-level checks the run must meet to pass, from 1 to 20."""
    content_hash: NotRequired["str"]
    """A SHA-256 hash of the rule's caseCriteria and gates, in the form sha256:<64 hex digits>. Output only; ignored on input. Member order and explicit default values do not affect the hash; list order does."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentRule) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.rule_source

    out["source"] = capo_cloudwatchomni.types.rule_source._serialize_cbor(
        value["source"]
    )
    if "name" in value:
        out["name"] = value["name"]
    if "case_criteria" in value:
        import capo_cloudwatchomni.types.case_criterion_list

        out["caseCriteria"] = (
            capo_cloudwatchomni.types.case_criterion_list._serialize_cbor(
                value["case_criteria"]
            )
        )
    import capo_cloudwatchomni.types.run_gate_list

    out["gates"] = capo_cloudwatchomni.types.run_gate_list._serialize_cbor(
        value["gates"]
    )
    if "content_hash" in value:
        out["contentHash"] = value["content_hash"]
    return out


def _deserialize_cbor(data: dict) -> ExperimentRule:
    out: ExperimentRule = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_cloudwatchomni.types.rule_source

        out["source"] = capo_cloudwatchomni.types.rule_source._deserialize_cbor(
            data["source"]
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_cloudwatchomni.types.rule_source.RuleSource", ""
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("caseCriteria") is not None:
        import capo_cloudwatchomni.types.case_criterion_list

        out["case_criteria"] = (
            capo_cloudwatchomni.types.case_criterion_list._deserialize_cbor(
                data["caseCriteria"]
            )
        )
    if data.get("gates") is not None:
        import capo_cloudwatchomni.types.run_gate_list

        out["gates"] = capo_cloudwatchomni.types.run_gate_list._deserialize_cbor(
            data["gates"]
        )
    else:
        out["gates"] = []
    if data.get("contentHash") is not None:
        out["content_hash"] = data["contentHash"]
    return out


def _redact_sensitive(value: ExperimentRule) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "case_criteria" in value:
        import capo_cloudwatchomni.types.case_criterion_list

        out["case_criteria"] = (
            capo_cloudwatchomni.types.case_criterion_list._redact_sensitive(
                value["case_criteria"]
            )
        )
    return out
