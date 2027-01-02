"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeException``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_securitylake.types.region
    import capo_securitylake.types.safe_string


class DataLakeException(TypedDict, closed=True):
    region: NotRequired["capo_securitylake.types.region.Region"]
    """<p>The Amazon Web Services Regions where the exception occurred.</p>"""
    exception: NotRequired["capo_securitylake.types.safe_string.SafeString"]
    """<p>The underlying exception of a Security Lake exception.</p>"""
    remediation: NotRequired["capo_securitylake.types.safe_string.SafeString"]
    """<p>List of all remediation steps for a Security Lake exception.</p>"""
    timestamp: NotRequired["datetime.datetime"]
    """<p>This error can occur if you configure the wrong timestamp format, or if the subset of entries used for validation had errors or missing values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataLakeException:
    out: DataLakeException = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("exception") is not None:
        out["exception"] = data["exception"]
    if data.get("remediation") is not None:
        out["remediation"] = data["remediation"]
    if data.get("timestamp") is not None:
        import datetime

        out["timestamp"] = datetime.datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )
    return out
