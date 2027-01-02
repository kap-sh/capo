"""Generated from Smithy shape ``com.amazonaws.comprehend#DocumentClassifierAugmentedManifestsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.augmented_manifests_list_item

DocumentClassifierAugmentedManifestsList: TypeAlias = list[
    "capo_comprehend.types.augmented_manifests_list_item.AugmentedManifestsListItem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentClassifierAugmentedManifestsList) -> list:
    import capo_comprehend.types.augmented_manifests_list_item

    out: list = []
    for item in value:
        out.append(
            capo_comprehend.types.augmented_manifests_list_item._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> DocumentClassifierAugmentedManifestsList:
    import capo_comprehend.types.augmented_manifests_list_item

    out: DocumentClassifierAugmentedManifestsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.augmented_manifests_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DocumentClassifierAugmentedManifestsList) -> list:
    import capo_comprehend.types.augmented_manifests_list_item

    out: list = []
    for item in value:
        out.append(
            capo_comprehend.types.augmented_manifests_list_item._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> DocumentClassifierAugmentedManifestsList:
    import capo_comprehend.types.augmented_manifests_list_item

    out: DocumentClassifierAugmentedManifestsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.augmented_manifests_list_item._deserialize_cbor(item)
        )
    return out
