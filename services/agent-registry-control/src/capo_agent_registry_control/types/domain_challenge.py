"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#DomainChallenge``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.challenge_record_name
    import capo_agent_registry_control.types.challenge_record_value


class DomainChallenge(TypedDict, closed=True):
    record_name: (
        "capo_agent_registry_control.types.challenge_record_name.ChallengeRecordName"
    )
    """<p>The name of the DNS TXT record to create, such as <code>_acme-challenge.example.com</code>.</p>"""
    record_value: (
        "capo_agent_registry_control.types.challenge_record_value.ChallengeRecordValue"
    )
    """<p>The value to publish in the DNS TXT record. A new value is issued each time verification restarts, and earlier values no longer verify the domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DomainChallenge) -> dict:
    out: dict = {}
    out["recordName"] = value["record_name"]
    out["recordValue"] = value["record_value"]
    return out


def deserialize_json(data: dict) -> DomainChallenge:
    out: DomainChallenge = {}  # type: ignore[typeddict-item]
    if data.get("recordName") is not None:
        out["record_name"] = data["recordName"]
    else:
        out["record_name"] = ""
    if data.get("recordValue") is not None:
        out["record_value"] = data["recordValue"]
    else:
        out["record_value"] = ""
    return out
