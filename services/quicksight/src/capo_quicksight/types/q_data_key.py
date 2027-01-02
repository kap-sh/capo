"""Generated from Smithy shape ``com.amazonaws.quicksight#QDataKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.q_data_key_type
    import capo_quicksight.types.string


class QDataKey(TypedDict, closed=True):
    q_data_key_arn: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ARN of the KMS key that is registered to a Quick Sight account for encryption and decryption use as a <code>QDataKey</code>.</p>"""
    q_data_key_type: NotRequired["capo_quicksight.types.q_data_key_type.QDataKeyType"]
    """<p>The type of <code>QDataKey</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QDataKey:
    out: QDataKey = {}  # type: ignore[typeddict-item]
    if data.get("QDataKeyArn") is not None:
        out["q_data_key_arn"] = data["QDataKeyArn"]
    if data.get("QDataKeyType") is not None:
        import capo_quicksight.types.q_data_key_type

        out["q_data_key_type"] = (
            capo_quicksight.types.q_data_key_type._deserialize_json(
                data["QDataKeyType"]
            )
        )
    return out
