"""Generated from Smithy shape ``com.amazonaws.dax#SSEDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dax.types.sse_status


class SSEDescription(TypedDict, closed=True):
    status: NotRequired["capo_dax.types.sse_status.SSEStatus"]
    """<p>The current state of server-side encryption:</p> <ul> <li> <p> <code>ENABLING</code> - Server-side encryption is being enabled.</p> </li> <li> <p> <code>ENABLED</code> - Server-side encryption is enabled.</p> </li> <li> <p> <code>DISABLING</code> - Server-side encryption is being disabled.</p> </li> <li> <p> <code>DISABLED</code> - Server-side encryption is disabled.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SSEDescription:
    out: SSEDescription = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_dax.types.sse_status

        out["status"] = capo_dax.types.sse_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
