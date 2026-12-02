"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#ConnectivityState``."""

from typing import Literal, TypeAlias, cast

"""<p>Provisioning state of the connectivity EventBridge sets up between a subscriber and its target cluster. Covers all of that setup (for PRIVATE connectivity: the VPC connection, DNS records, and related resources), so it can lag the state the target service reports for the VPC connection. Distinct from the customer-controlled subscriber State (RUNNING/STOPPED). PROVISIONING: provisioning is in progress. PROVISION_FAILED: provisioning failed; see StateReason. ACTIVE: provisioning is complete and the subscriber is ready for delivery.</p>"""
ConnectivityState: TypeAlias = Literal[
    "PROVISIONING",
    "PROVISION_FAILED",
    "ACTIVE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectivityState) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectivityState:
    return cast(ConnectivityState, data)
