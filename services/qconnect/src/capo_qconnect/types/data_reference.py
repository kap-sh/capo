"""Generated from Smithy shape ``com.amazonaws.qconnect#DataReference``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.content_reference
    import capo_qconnect.types.generative_reference
    import capo_qconnect.types.suggested_message_reference


class DataReferenceContentReferenceMember(TypedDict, closed=True):
    contentReference: "capo_qconnect.types.content_reference.ContentReference"


class DataReferenceGenerativeReferenceMember(TypedDict, closed=True):
    generativeReference: "capo_qconnect.types.generative_reference.GenerativeReference"


class DataReferenceSuggestedMessageReferenceMember(TypedDict, closed=True):
    suggestedMessageReference: (
        "capo_qconnect.types.suggested_message_reference.SuggestedMessageReference"
    )


DataReference: TypeAlias = (
    DataReferenceContentReferenceMember
    | DataReferenceGenerativeReferenceMember
    | DataReferenceSuggestedMessageReferenceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataReference:
    if data.get("contentReference") is not None:
        import capo_qconnect.types.content_reference

        return {
            "contentReference": capo_qconnect.types.content_reference._deserialize_json(
                data["contentReference"]
            )
        }
    elif data.get("generativeReference") is not None:
        import capo_qconnect.types.generative_reference

        return {
            "generativeReference": capo_qconnect.types.generative_reference._deserialize_json(
                data["generativeReference"]
            )
        }
    elif data.get("suggestedMessageReference") is not None:
        import capo_qconnect.types.suggested_message_reference

        return {
            "suggestedMessageReference": capo_qconnect.types.suggested_message_reference._deserialize_json(
                data["suggestedMessageReference"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DataReference: no recognized variant key")
