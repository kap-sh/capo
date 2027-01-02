"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness.errors import SerializationError
from capo_qbusiness.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qbusiness.types.s3


class DocumentContentBlobMember(TypedDict, closed=True):
    blob: "bytes"


class DocumentContentS3Member(TypedDict, closed=True):
    s3: "capo_qbusiness.types.s3.S3"


DocumentContent: TypeAlias = (
    DocumentContentBlobMember | DocumentContentS3Member | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DocumentContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "blob" in value:
        import capo_qbusiness.types._prelude.blob

        return {
            "blob": capo_qbusiness.types._prelude.blob._serialize_json(value["blob"])
        }
    elif "s3" in value:
        import capo_qbusiness.types.s3

        return {"s3": capo_qbusiness.types.s3._serialize_json(value["s3"])}
    else:
        raise SerializationError("DocumentContent: no variant present")
