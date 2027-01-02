"""Generated from Smithy shape ``com.amazonaws.artifact#InquiryContent``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_artifact.errors import SerializationError
from capo_artifact.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_artifact.types.inquiry_file_content
    import capo_artifact.types.long_string_attribute


class InquiryContentQueryMember(TypedDict, closed=True):
    query: "capo_artifact.types.long_string_attribute.LongStringAttribute"


class InquiryContentFileContentMember(TypedDict, closed=True):
    fileContent: "capo_artifact.types.inquiry_file_content.InquiryFileContent"


InquiryContent: TypeAlias = (
    InquiryContentQueryMember | InquiryContentFileContentMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: InquiryContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InquiryContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "query" in value:
        return {"query": value["query"]}
    elif "fileContent" in value:
        import capo_artifact.types.inquiry_file_content

        return {
            "fileContent": capo_artifact.types.inquiry_file_content._serialize_json(
                value["fileContent"]
            )
        }
    else:
        raise SerializationError("InquiryContent: no variant present")
