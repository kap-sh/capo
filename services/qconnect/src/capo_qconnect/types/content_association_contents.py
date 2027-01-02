"""Generated from Smithy shape ``com.amazonaws.qconnect#ContentAssociationContents``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError, SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.amazon_connect_guide_association_data


class ContentAssociationContentsAmazonConnectGuideAssociationMember(
    TypedDict, closed=True
):
    amazonConnectGuideAssociation: "capo_qconnect.types.amazon_connect_guide_association_data.AmazonConnectGuideAssociationData"


ContentAssociationContents: TypeAlias = (
    ContentAssociationContentsAmazonConnectGuideAssociationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ContentAssociationContents) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentAssociationContents: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "amazonConnectGuideAssociation" in value:
        import capo_qconnect.types.amazon_connect_guide_association_data

        return {
            "amazonConnectGuideAssociation": capo_qconnect.types.amazon_connect_guide_association_data._serialize_json(
                value["amazonConnectGuideAssociation"]
            )
        }
    else:
        raise SerializationError("ContentAssociationContents: no variant present")


def _deserialize_json(data: dict) -> ContentAssociationContents:
    if data.get("amazonConnectGuideAssociation") is not None:
        import capo_qconnect.types.amazon_connect_guide_association_data

        return {
            "amazonConnectGuideAssociation": capo_qconnect.types.amazon_connect_guide_association_data._deserialize_json(
                data["amazonConnectGuideAssociation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ContentAssociationContents: no recognized variant key"
        )
