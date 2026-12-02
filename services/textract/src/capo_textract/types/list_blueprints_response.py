"""Generated from Smithy shape ``com.amazonaws.textract#ListBlueprintsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_summary_list
    import capo_textract.types.intelligence_pagination_token


class ListBlueprintsResponse(TypedDict, closed=True):
    blueprints: "capo_textract.types.blueprint_summary_list.BlueprintSummaryList"
    """<p>A list of blueprint summaries that match the request.</p>"""
    next_token: NotRequired[
        "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
    ]
    """<p>A pagination token to use in a subsequent call to <code>ListBlueprints</code> to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListBlueprintsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.blueprint_summary_list

    out["Blueprints"] = (
        capo_textract.types.blueprint_summary_list.serialize_aws_json_1_1(
            value["blueprints"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListBlueprintsResponse:
    out: ListBlueprintsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_summary_list

        out["blueprints"] = (
            capo_textract.types.blueprint_summary_list.deserialize_aws_json_1_1(
                data["Blueprints"]
            )
        )
    else:
        out["blueprints"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListBlueprintsResponse) -> dict:
    out: dict = {}
    import capo_textract.types.blueprint_summary_list

    out["Blueprints"] = capo_textract.types.blueprint_summary_list.serialize_cbor(
        value["blueprints"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListBlueprintsResponse:
    out: ListBlueprintsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Blueprints") is not None:
        import capo_textract.types.blueprint_summary_list

        out["blueprints"] = capo_textract.types.blueprint_summary_list.deserialize_cbor(
            data["Blueprints"]
        )
    else:
        out["blueprints"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
