"""Generated from Smithy shape ``com.amazonaws.sesv2#VerificationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.soa_record
    import capo_sesv2.types.timestamp
    import capo_sesv2.types.verification_error


class VerificationInfo(TypedDict, closed=True):
    last_checked_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The last time a verification attempt was made for this identity.</p>"""
    last_success_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The last time a successful verification was made for this identity.</p>"""
    error_type: NotRequired["capo_sesv2.types.verification_error.VerificationError"]
    """<p>Provides the reason for the failure describing why Amazon SES was not able to successfully verify the identity. Below are the possible values: </p> <ul> <li> <p> <code>INVALID_VALUE</code> – Amazon SES was able to find the record, but the value contained within the record was invalid. Ensure you have published the correct values for the record.</p> </li> <li> <p> <code>TYPE_NOT_FOUND</code> – The queried hostname exists but does not have the requested type of DNS record. Ensure that you have published the correct type of DNS record.</p> </li> <li> <p> <code>HOST_NOT_FOUND</code> – The queried hostname does not exist or was not reachable at the time of the request. Ensure that you have published the required DNS record(s). </p> </li> <li> <p> <code>SERVICE_ERROR</code> – A temporary issue is preventing Amazon SES from determining the verification status of the domain.</p> </li> <li> <p> <code>DNS_SERVER_ERROR</code> – The DNS server encountered an issue and was unable to complete the request.</p> </li> <li> <p> <code>REPLICATION_ACCESS_DENIED</code> – The verification failed because the user does not have the required permissions to replicate the DKIM key from the primary region. Ensure you have the necessary permissions in both primary and replica regions. </p> </li> <li> <p> <code>REPLICATION_PRIMARY_NOT_FOUND</code> – The verification failed because no corresponding identity was found in the specified primary region. Ensure the identity exists in the primary region before attempting replication. </p> </li> <li> <p> <code>REPLICATION_PRIMARY_BYO_DKIM_NOT_SUPPORTED</code> – The verification failed because the identity in the primary region is configured with Bring Your Own DKIM (BYODKIM). DKIM key replication is only supported for identities using Easy DKIM. </p> </li> <li> <p> <code>REPLICATION_REPLICA_AS_PRIMARY_NOT_SUPPORTED</code> – The verification failed because the specified primary identity is a replica of another identity, and multi-level replication is not supported; the primary identity must be a non-replica identity. </p> </li> <li> <p> <code>REPLICATION_PRIMARY_INVALID_REGION</code> – The verification failed due to an invalid primary region specified. Ensure you provide a valid Amazon Web Services region where Amazon SES is available and different from the replica region. </p> </li> </ul>"""
    soa_record: NotRequired["capo_sesv2.types.soa_record.SOARecord"]
    """<p>An object that contains information about the start of authority (SOA) record associated with the identity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerificationInfo:
    out: VerificationInfo = {}  # type: ignore[typeddict-item]
    if data.get("LastCheckedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_checked_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastCheckedTimestamp"]
        )
    if data.get("LastSuccessTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["last_success_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastSuccessTimestamp"]
        )
    if data.get("ErrorType") is not None:
        import capo_sesv2.types.verification_error

        out["error_type"] = capo_sesv2.types.verification_error._deserialize_json(
            data["ErrorType"]
        )
    if data.get("SOARecord") is not None:
        import capo_sesv2.types.soa_record

        out["soa_record"] = capo_sesv2.types.soa_record._deserialize_json(
            data["SOARecord"]
        )
    return out
