"""Generated from Smithy shape ``com.amazonaws.acmpca#MultiRegionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.multi_region_type


class MultiRegionConfiguration(TypedDict, closed=True):
    multi_region_type: NotRequired[
        "capo_acm_pca.types.multi_region_type.MultiRegionType"
    ]
    """<p>Whether the private CA is the primary (<code>PRIMARY</code>) or a replica (<code>REPLICA</code>) of a multi-Region CA.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MultiRegionConfiguration) -> dict:
    out: dict = {}
    if "multi_region_type" in value:
        import capo_acm_pca.types.multi_region_type

        out["MultiRegionType"] = (
            capo_acm_pca.types.multi_region_type.serialize_aws_json_1_1(
                value["multi_region_type"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> MultiRegionConfiguration:
    out: MultiRegionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MultiRegionType") is not None:
        import capo_acm_pca.types.multi_region_type

        out["multi_region_type"] = (
            capo_acm_pca.types.multi_region_type.deserialize_aws_json_1_1(
                data["MultiRegionType"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MultiRegionConfiguration) -> dict:
    out: dict = {}
    if "multi_region_type" in value:
        import capo_acm_pca.types.multi_region_type

        out["MultiRegionType"] = capo_acm_pca.types.multi_region_type.serialize_cbor(
            value["multi_region_type"]
        )
    return out


def deserialize_cbor(data: dict) -> MultiRegionConfiguration:
    out: MultiRegionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MultiRegionType") is not None:
        import capo_acm_pca.types.multi_region_type

        out["multi_region_type"] = (
            capo_acm_pca.types.multi_region_type.deserialize_cbor(
                data["MultiRegionType"]
            )
        )
    return out
