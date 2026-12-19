"""Generated from Smithy shape ``com.amazonaws.coda#GetLinkedAccountOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.linked_account_detail


class GetLinkedAccountOutput(TypedDict, closed=True):
    linked_account: "capo_coda.types.linked_account_detail.LinkedAccountDetail"
    """<p>The linked account.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetLinkedAccountOutput) -> dict:
    out: dict = {}
    import capo_coda.types.linked_account_detail

    out["LinkedAccount"] = capo_coda.types.linked_account_detail.serialize_aws_json_1_0(
        value["linked_account"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetLinkedAccountOutput:
    out: GetLinkedAccountOutput = {}  # type: ignore[typeddict-item]
    if data.get("LinkedAccount") is not None:
        import capo_coda.types.linked_account_detail

        out["linked_account"] = (
            capo_coda.types.linked_account_detail.deserialize_aws_json_1_0(
                data["LinkedAccount"]
            )
        )
    else:
        raise DeserializationError("GetLinkedAccountOutput.linked_account required")
    return out
