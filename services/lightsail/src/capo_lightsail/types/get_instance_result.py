"""Generated from Smithy shape ``com.amazonaws.lightsail#GetInstanceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.instance


class GetInstanceResult(TypedDict, closed=True):
    instance: NotRequired["capo_lightsail.types.instance.Instance"]
    """<p>An array of key-value pairs containing information about the specified instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInstanceResult:
    out: GetInstanceResult = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_lightsail.types.instance

        out["instance"] = capo_lightsail.types.instance._deserialize_aws_json_1_1(
            data["instance"]
        )
    return out
