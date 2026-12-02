"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveTraceEventAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_action_list
    import capo_context.types.agentic_retrieve_failure_list
    import capo_context.types.agentic_retrieve_step
    import capo_context.types.agentic_retrieve_step_status
    import capo_context.types.agentic_retrieve_warning_list
    import capo_context.types.trace_message


class AgenticRetrieveTraceEventAttributes(TypedDict, closed=True):
    step: "capo_context.types.agentic_retrieve_step.AgenticRetrieveStep"
    """<p>The step of the agent loop that this event reports on. Valid values:</p> <ul> <li> <p> <code>Planning</code> - The agent is planning which retrievals to run.</p> </li> <li> <p> <code>Retrieval</code> - The agent is running a retrieval.</p> </li> </ul>"""
    status: "capo_context.types.agentic_retrieve_step_status.AgenticRetrieveStepStatus"
    """<p>The status of the step. Valid values:</p> <ul> <li> <p> <code>IN_PROGRESS</code> - The step started.</p> </li> <li> <p> <code>SUCCEEDED</code> - The step finished successfully.</p> </li> <li> <p> <code>FAILED</code> - The step failed. <code>failures</code> describes why.</p> </li> </ul>"""
    message: "capo_context.types.trace_message.TraceMessage"
    """<p>Human-readable description of the step's state.</p>"""
    actions: NotRequired[
        "capo_context.types.agentic_retrieve_action_list.AgenticRetrieveActionList"
    ]
    """<p>The retrievals the agent planned. Present on Planning events only.</p>"""
    warnings: NotRequired[
        "capo_context.types.agentic_retrieve_warning_list.AgenticRetrieveWarningList"
    ]
    """<p>Problems that did not stop the step.</p>"""
    failures: NotRequired[
        "capo_context.types.agentic_retrieve_failure_list.AgenticRetrieveFailureList"
    ]
    """<p>Problems that failed the step.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveTraceEventAttributes) -> dict:
    out: dict = {}
    import capo_context.types.agentic_retrieve_step

    out["step"] = capo_context.types.agentic_retrieve_step.serialize_cbor(value["step"])
    import capo_context.types.agentic_retrieve_step_status

    out["status"] = capo_context.types.agentic_retrieve_step_status.serialize_cbor(
        value["status"]
    )
    out["message"] = value["message"]
    if "actions" in value:
        import capo_context.types.agentic_retrieve_action_list

        out["actions"] = capo_context.types.agentic_retrieve_action_list.serialize_cbor(
            value["actions"]
        )
    if "warnings" in value:
        import capo_context.types.agentic_retrieve_warning_list

        out["warnings"] = (
            capo_context.types.agentic_retrieve_warning_list.serialize_cbor(
                value["warnings"]
            )
        )
    if "failures" in value:
        import capo_context.types.agentic_retrieve_failure_list

        out["failures"] = (
            capo_context.types.agentic_retrieve_failure_list.serialize_cbor(
                value["failures"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveTraceEventAttributes:
    out: AgenticRetrieveTraceEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("step") is not None:
        import capo_context.types.agentic_retrieve_step

        out["step"] = capo_context.types.agentic_retrieve_step.deserialize_cbor(
            data["step"]
        )
    else:
        import typing

        out["step"] = typing.cast(
            "capo_context.types.agentic_retrieve_step.AgenticRetrieveStep", ""
        )
    if data.get("status") is not None:
        import capo_context.types.agentic_retrieve_step_status

        out["status"] = (
            capo_context.types.agentic_retrieve_step_status.deserialize_cbor(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_context.types.agentic_retrieve_step_status.AgenticRetrieveStepStatus",
            "",
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("actions") is not None:
        import capo_context.types.agentic_retrieve_action_list

        out["actions"] = (
            capo_context.types.agentic_retrieve_action_list.deserialize_cbor(
                data["actions"]
            )
        )
    if data.get("warnings") is not None:
        import capo_context.types.agentic_retrieve_warning_list

        out["warnings"] = (
            capo_context.types.agentic_retrieve_warning_list.deserialize_cbor(
                data["warnings"]
            )
        )
    if data.get("failures") is not None:
        import capo_context.types.agentic_retrieve_failure_list

        out["failures"] = (
            capo_context.types.agentic_retrieve_failure_list.deserialize_cbor(
                data["failures"]
            )
        )
    return out


def redact_sensitive(value: AgenticRetrieveTraceEventAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message" in value:
        out["message"] = "*** Sensitive Data Redacted ***"
    if "actions" in value:
        import capo_context.types.agentic_retrieve_action_list

        out["actions"] = (
            capo_context.types.agentic_retrieve_action_list.redact_sensitive(
                value["actions"]
            )
        )
    if "warnings" in value:
        import capo_context.types.agentic_retrieve_warning_list

        out["warnings"] = (
            capo_context.types.agentic_retrieve_warning_list.redact_sensitive(
                value["warnings"]
            )
        )
    if "failures" in value:
        import capo_context.types.agentic_retrieve_failure_list

        out["failures"] = (
            capo_context.types.agentic_retrieve_failure_list.redact_sensitive(
                value["failures"]
            )
        )
    return out
