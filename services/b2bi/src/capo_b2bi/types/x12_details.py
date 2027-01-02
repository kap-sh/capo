"""Generated from Smithy shape ``com.amazonaws.b2bi#X12Details``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_b2bi.types.x12_transaction_set
    import capo_b2bi.types.x12_version


class X12Details(TypedDict, closed=True):
    transaction_set: NotRequired[
        "capo_b2bi.types.x12_transaction_set.X12TransactionSet"
    ]
    """<p>Returns an enumerated type where each value identifies an X12 transaction set. Transaction sets are maintained by the X12 Accredited Standards Committee.</p>"""
    version: NotRequired["capo_b2bi.types.x12_version.X12Version"]
    """<p>Returns the version to use for the specified X12 transaction set.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: X12Details) -> dict:
    out: dict = {}
    if "transaction_set" in value:
        import capo_b2bi.types.x12_transaction_set

        out["transactionSet"] = (
            capo_b2bi.types.x12_transaction_set._serialize_aws_json_1_0(
                value["transaction_set"]
            )
        )
    if "version" in value:
        import capo_b2bi.types.x12_version

        out["version"] = capo_b2bi.types.x12_version._serialize_aws_json_1_0(
            value["version"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> X12Details:
    out: X12Details = {}  # type: ignore[typeddict-item]
    if data.get("transactionSet") is not None:
        import capo_b2bi.types.x12_transaction_set

        out["transaction_set"] = (
            capo_b2bi.types.x12_transaction_set._deserialize_aws_json_1_0(
                data["transactionSet"]
            )
        )
    if data.get("version") is not None:
        import capo_b2bi.types.x12_version

        out["version"] = capo_b2bi.types.x12_version._deserialize_aws_json_1_0(
            data["version"]
        )
    return out
