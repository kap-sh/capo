"""Generated from Smithy shape ``com.amazonaws.autoscaling#PutAccountSettingType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.ascii_string_max_len255


class PutAccountSettingType(TypedDict, closed=True):
    name: NotRequired[
        "capo_auto_scaling.types.ascii_string_max_len255.AsciiStringMaxLen255"
    ]
    """<p> The name of the account setting to modify. Each account setting has a unique name that identifies the specific feature it controls. </p>"""
    value: NotRequired[
        "capo_auto_scaling.types.ascii_string_max_len255.AsciiStringMaxLen255"
    ]
    """<p> The value for the account setting. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PutAccountSettingType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))
