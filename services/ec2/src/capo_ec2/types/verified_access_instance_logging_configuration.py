"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessInstanceLoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_logs


class VerifiedAccessInstanceLoggingConfiguration(TypedDict, closed=True):
    verified_access_instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services Verified Access instance.</p>"""
    access_logs: NotRequired["capo_ec2.types.verified_access_logs.VerifiedAccessLogs"]
    """<p>Details about the logging options.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessInstanceLoggingConfiguration:
    out: VerifiedAccessInstanceLoggingConfiguration = {}  # type: ignore[typeddict-item]
    child_verified_access_instance_id = el.find("verifiedAccessInstanceId")
    if child_verified_access_instance_id is not None:
        out["verified_access_instance_id"] = str(
            child_verified_access_instance_id.text or ""
        )
    child_access_logs = el.find("accessLogs")
    if child_access_logs is not None:
        import capo_ec2.types.verified_access_logs

        out["access_logs"] = capo_ec2.types.verified_access_logs._deserialize_ec2_query(
            child_access_logs
        )
    return out
