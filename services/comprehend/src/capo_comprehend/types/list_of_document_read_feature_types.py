"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfDocumentReadFeatureTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.document_read_feature_types

ListOfDocumentReadFeatureTypes: TypeAlias = list[
    "capo_comprehend.types.document_read_feature_types.DocumentReadFeatureTypes"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOfDocumentReadFeatureTypes) -> list:
    import capo_comprehend.types.document_read_feature_types

    out: list = []
    for item in value:
        out.append(
            capo_comprehend.types.document_read_feature_types._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ListOfDocumentReadFeatureTypes:
    import capo_comprehend.types.document_read_feature_types

    out: ListOfDocumentReadFeatureTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.document_read_feature_types._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListOfDocumentReadFeatureTypes) -> list:
    import capo_comprehend.types.document_read_feature_types

    out: list = []
    for item in value:
        out.append(
            capo_comprehend.types.document_read_feature_types._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> ListOfDocumentReadFeatureTypes:
    import capo_comprehend.types.document_read_feature_types

    out: ListOfDocumentReadFeatureTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.document_read_feature_types._deserialize_cbor(item)
        )
    return out
