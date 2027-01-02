"""Generated from Smithy shape ``com.amazonaws.textract#QueriesConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.queries


class QueriesConfig(TypedDict, closed=True):
    queries: "capo_textract.types.queries.Queries"
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueriesConfig) -> dict:
    out: dict = {}
    import capo_textract.types.queries

    out["Queries"] = capo_textract.types.queries._serialize_aws_json_1_1(
        value["queries"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: QueriesConfig) -> dict:
    out: dict = {}
    import capo_textract.types.queries

    out["Queries"] = capo_textract.types.queries._serialize_cbor(value["queries"])
    return out
