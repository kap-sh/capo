"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a registry record. A record is <code>DRAFT</code> before it is submitted, <code>PENDING_APPROVAL</code> while it awaits curator review, and <code>APPROVED</code> after it is approved and discoverable. Rejecting a newer revision keeps the last approved revision discoverable. A <code>DEPRECATED</code> record isn't discoverable. <code>CREATING</code>, <code>UPDATING</code>, <code>CREATE_FAILED</code>, and <code>UPDATE_FAILED</code> reflect an asynchronous change that is in progress or has failed. <code>CREATE_PENDING_AUTH</code> and <code>UPDATE_PENDING_AUTH</code> mean that the record waits for a GitHub user to authorize access before it synchronizes from its GitHub source.</p>"""
RegistryRecordStatus: TypeAlias = Literal[
    "DRAFT",
    "PENDING_APPROVAL",
    "APPROVED",
    "REJECTED",
    "DEPRECATED",
    "CREATING",
    "UPDATING",
    "CREATE_FAILED",
    "UPDATE_FAILED",
    "CREATE_PENDING_AUTH",
    "UPDATE_PENDING_AUTH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordStatus) -> str:
    return value


def _deserialize_json(data: str) -> RegistryRecordStatus:
    return cast(RegistryRecordStatus, data)
