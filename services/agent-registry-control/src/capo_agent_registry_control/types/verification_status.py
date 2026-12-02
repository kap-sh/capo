"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#VerificationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The domain verification status of a publisher:</p> <ul> <li> <p> <code>ACTION_REQUIRED</code> - The registry is waiting to find the DNS TXT record described by <code>domainChallenge</code>.</p> </li> <li> <p> <code>ACTIVE</code> - The domain is verified. You can associate registry records with the publisher.</p> </li> <li> <p> <code>SUSPENDED</code> - The domain was verified, but a later check found the TXT record missing or changed. The publisher returns to <code>ACTIVE</code> when the record is found again, and becomes <code>FAILED</code> if the record stays missing. If you can't restore the record, call <code>ValidatePublisher</code> to restart verification with a new challenge.</p> </li> <li> <p> <code>FAILED</code> - Verification didn't succeed, for example because the TXT record wasn't found in time or another account verified the domain first. Call <code>ValidatePublisher</code> to try again.</p> </li> <li> <p> <code>DELETING</code> - A delete is in progress. You can't associate registry records with the publisher.</p> </li> </ul>"""
VerificationStatus: TypeAlias = Literal[
    "ACTION_REQUIRED",
    "ACTIVE",
    "FAILED",
    "SUSPENDED",
    "DELETING",
]


# --- restJson1 ser/de ---
def serialize_json(value: VerificationStatus) -> str:
    return value


def deserialize_json(data: str) -> VerificationStatus:
    return cast(VerificationStatus, data)
