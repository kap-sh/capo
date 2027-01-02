"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AliasRouting``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_arn


class AliasRouting(TypedDict, closed=True):
    alias_arn: "capo_amplifygen3.types.alias_arn.AliasArn"
    """<p>The Amazon Resource Name (ARN) of the alias.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AliasRouting) -> dict:
    out: dict = {}
    out["AliasArn"] = value["alias_arn"]
    return out


def _deserialize_json(data: dict) -> AliasRouting:
    out: AliasRouting = {}  # type: ignore[typeddict-item]
    if data.get("AliasArn") is not None:
        out["alias_arn"] = data["AliasArn"]
    else:
        out["alias_arn"] = ""
    return out
