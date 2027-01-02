"""Generated from Smithy shape ``com.amazonaws.lightsail#AccessKeyLastUsed``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.string


class AccessKeyLastUsed(TypedDict, closed=True):
    last_used_date: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The date and time when the access key was most recently used.</p> <p>This value is null if the access key has not been used.</p>"""
    region: NotRequired["capo_lightsail.types.string.string"]
    """<p>The Amazon Web Services Region where this access key was most recently used.</p> <p>This value is <code>N/A</code> if the access key has not been used.</p>"""
    service_name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the Amazon Web Services service with which this access key was most recently used.</p> <p>This value is <code>N/A</code> if the access key has not been used.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AccessKeyLastUsed:
    out: AccessKeyLastUsed = {}  # type: ignore[typeddict-item]
    if data.get("lastUsedDate") is not None:
        import capo_lightsail.types.iso_date

        out["last_used_date"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["lastUsedDate"]
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    return out
