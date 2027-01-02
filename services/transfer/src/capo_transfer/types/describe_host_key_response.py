"""Generated from Smithy shape ``com.amazonaws.transfer#DescribeHostKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_transfer.types.described_host_key


class DescribeHostKeyResponse(TypedDict, closed=True):
    host_key: "capo_transfer.types.described_host_key.DescribedHostKey"
    """<p>Returns the details for the specified host key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHostKeyResponse:
    out: DescribeHostKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("HostKey") is not None:
        import capo_transfer.types.described_host_key

        out["host_key"] = (
            capo_transfer.types.described_host_key._deserialize_aws_json_1_1(
                data["HostKey"]
            )
        )
    else:
        raise DeserializationError("DescribeHostKeyResponse.host_key required")
    return out
