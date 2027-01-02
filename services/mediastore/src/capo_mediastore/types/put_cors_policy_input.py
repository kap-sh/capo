"""Generated from Smithy shape ``com.amazonaws.mediastore#PutCorsPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediastore.types.container_name
    import capo_mediastore.types.cors_policy


class PutCorsPolicyInput(TypedDict, closed=True):
    container_name: "capo_mediastore.types.container_name.ContainerName"
    """<p>The name of the container that you want to assign the CORS policy to.</p>"""
    cors_policy: "capo_mediastore.types.cors_policy.CorsPolicy"
    """<p>The CORS policy to apply to the container. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutCorsPolicyInput) -> dict:
    out: dict = {}
    out["ContainerName"] = value["container_name"]
    import capo_mediastore.types.cors_policy

    out["CorsPolicy"] = capo_mediastore.types.cors_policy._serialize_aws_json_1_1(
        value["cors_policy"]
    )
    return out
