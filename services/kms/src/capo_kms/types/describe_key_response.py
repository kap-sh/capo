"""Generated from Smithy shape ``com.amazonaws.kms#DescribeKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kms.types.key_metadata


class DescribeKeyResponse(TypedDict, closed=True):
    key_metadata: NotRequired["capo_kms.types.key_metadata.KeyMetadata"]
    """<p>Metadata associated with the key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeKeyResponse:
    out: DescribeKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("KeyMetadata") is not None:
        import capo_kms.types.key_metadata

        out["key_metadata"] = capo_kms.types.key_metadata._deserialize_aws_json_1_1(
            data["KeyMetadata"]
        )
    return out
