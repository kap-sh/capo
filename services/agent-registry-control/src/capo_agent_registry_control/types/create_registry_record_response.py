"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#CreateRegistryRecordResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.authorization_data
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.registry_record_status


class CreateRegistryRecordResponse(TypedDict, closed=True):
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The ARN of the created registry record</p>"""
    status: (
        "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus"
    )
    """<p>The status of the registry record. <code>CREATING</code> means that the asynchronous workflow is in progress. <code>CREATE_PENDING_AUTH</code> means that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source. For the authorization link, see <code>authorizationData</code>.</p>"""
    authorization_data: NotRequired[
        "capo_agent_registry_control.types.authorization_data.AuthorizationData"
    ]
    """<p>The authorization that a GitHub user must complete before the record's synchronization starts. Present only in this response, and only while the status is <code>CREATE_PENDING_AUTH</code>. If the status is <code>CREATE_PENDING_AUTH</code> but this member is absent, call <code>UpdateRegistryRecord</code> with <code>triggerSynchronization</code> to get a new authorization link.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateRegistryRecordResponse) -> dict:
    out: dict = {}
    out["recordArn"] = value["record_arn"]
    import capo_agent_registry_control.types.registry_record_status

    out["status"] = (
        capo_agent_registry_control.types.registry_record_status.serialize_json(
            value["status"]
        )
    )
    if "authorization_data" in value:
        import capo_agent_registry_control.types.authorization_data

        out["authorizationData"] = (
            capo_agent_registry_control.types.authorization_data.serialize_json(
                value["authorization_data"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateRegistryRecordResponse:
    out: CreateRegistryRecordResponse = {}  # type: ignore[typeddict-item]
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    if data.get("status") is not None:
        import capo_agent_registry_control.types.registry_record_status

        out["status"] = (
            capo_agent_registry_control.types.registry_record_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_agent_registry_control.types.registry_record_status.RegistryRecordStatus",
            "",
        )
    if data.get("authorizationData") is not None:
        import capo_agent_registry_control.types.authorization_data

        out["authorization_data"] = (
            capo_agent_registry_control.types.authorization_data.deserialize_json(
                data["authorizationData"]
            )
        )
    return out


def redact_sensitive(value: CreateRegistryRecordResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_data" in value:
        import capo_agent_registry_control.types.authorization_data

        out["authorization_data"] = (
            capo_agent_registry_control.types.authorization_data.redact_sensitive(
                value["authorization_data"]
            )
        )
    return out
