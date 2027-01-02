"""Generated from Smithy shape ``com.amazonaws.acm#KeyUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.key_usage_name


class KeyUsage(TypedDict, closed=True):
    name: NotRequired["capo_acm.types.key_usage_name.KeyUsageName"]
    """<p>A string value that contains a Key Usage extension name.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> KeyUsage:
    out: KeyUsage = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_acm.types.key_usage_name

        out["name"] = capo_acm.types.key_usage_name._deserialize_aws_json_1_1(
            data["Name"]
        )
    return out
