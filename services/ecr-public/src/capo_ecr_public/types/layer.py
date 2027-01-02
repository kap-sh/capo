"""Generated from Smithy shape ``com.amazonaws.ecrpublic#Layer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.layer_availability
    import capo_ecr_public.types.layer_digest
    import capo_ecr_public.types.layer_size_in_bytes
    import capo_ecr_public.types.media_type


class Layer(TypedDict, closed=True):
    layer_digest: NotRequired["capo_ecr_public.types.layer_digest.LayerDigest"]
    """<p>The <code>sha256</code> digest of the image layer.</p>"""
    layer_availability: NotRequired[
        "capo_ecr_public.types.layer_availability.LayerAvailability"
    ]
    """<p>The availability status of the image layer.</p>"""
    layer_size: NotRequired[
        "capo_ecr_public.types.layer_size_in_bytes.LayerSizeInBytes"
    ]
    """<p>The size, in bytes, of the image layer.</p>"""
    media_type: NotRequired["capo_ecr_public.types.media_type.MediaType"]
    """<p>The media type of the layer, such as <code>application/vnd.docker.image.rootfs.diff.tar.gzip</code> or <code>application/vnd.oci.image.layer.v1.tar+gzip</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Layer:
    out: Layer = {}  # type: ignore[typeddict-item]
    if data.get("layerDigest") is not None:
        out["layer_digest"] = data["layerDigest"]
    if data.get("layerAvailability") is not None:
        import capo_ecr_public.types.layer_availability

        out["layer_availability"] = (
            capo_ecr_public.types.layer_availability._deserialize_aws_json_1_1(
                data["layerAvailability"]
            )
        )
    if data.get("layerSize") is not None:
        out["layer_size"] = data["layerSize"]
    if data.get("mediaType") is not None:
        out["media_type"] = data["mediaType"]
    return out
