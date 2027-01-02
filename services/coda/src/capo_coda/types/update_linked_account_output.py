"""Generated from Smithy shape ``com.amazonaws.coda#UpdateLinkedAccountOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.linked_account_detail


class UpdateLinkedAccountOutput(TypedDict, closed=True):
    linked_account: "capo_coda.types.linked_account_detail.LinkedAccountDetail"
    """<p>The updated linked account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateLinkedAccountOutput:
    out: UpdateLinkedAccountOutput = {}  # type: ignore[typeddict-item]
    if data.get("LinkedAccount") is not None:
        import capo_coda.types.linked_account_detail

        out["linked_account"] = (
            capo_coda.types.linked_account_detail._deserialize_aws_json_1_0(
                data["LinkedAccount"]
            )
        )
    else:
        raise DeserializationError("UpdateLinkedAccountOutput.linked_account required")
    return out
