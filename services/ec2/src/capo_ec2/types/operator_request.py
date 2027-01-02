"""Generated from Smithy shape ``com.amazonaws.ec2#OperatorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class OperatorRequest(TypedDict, closed=True):
    principal: NotRequired["capo_ec2.types.string.String"]
    """<p>The service provider that manages the resource.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: OperatorRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "principal" in value:
        pairs.append((f"{key_prefix}Principal", str(value["principal"])))
