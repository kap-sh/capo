"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#ResumePosition``."""

from typing import Literal, TypeAlias

"""<p>Position from which delivery resumes when a subscriber is unpaused. Honored only on an UpdateSubscriber call that transitions State from STOPPED to RUNNING (unpause); ignored on any other call and not accepted on Create. Defaults to LAST_PROCESSED when omitted.</p>"""
ResumePosition: TypeAlias = Literal[
    "LAST_PROCESSED",
    "LATEST",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResumePosition) -> str:
    return value
