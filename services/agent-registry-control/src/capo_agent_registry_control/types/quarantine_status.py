"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#QuarantineStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The quarantine status of the workload that a registry record describes. Valid values are:</p> <ul> <li> <p> <code>QUARANTINING</code>: The quarantine is in progress. Call <code>GetRegistryRecord</code> until the status is <code>QUARANTINED</code>.</p> </li> <li> <p> <code>QUARANTINED</code>: The service denies invocations of the workload and has stopped its active sessions.</p> </li> <li> <p> <code>UNQUARANTINING</code>: The service is lifting the quarantine. When it finishes, the record no longer has a quarantine status.</p> </li> </ul> <p>A record without a quarantine status is not quarantined.</p>"""
QuarantineStatus: TypeAlias = Literal[
    "QUARANTINING",
    "QUARANTINED",
    "UNQUARANTINING",
]


# --- restJson1 ser/de ---
def serialize_json(value: QuarantineStatus) -> str:
    return value


def deserialize_json(data: str) -> QuarantineStatus:
    return cast(QuarantineStatus, data)
