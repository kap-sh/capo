"""Generated from Smithy shape ``com.amazonaws.textract#CreateAdapterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.adapter_description
    import capo_textract.types.adapter_name
    import capo_textract.types.auto_update
    import capo_textract.types.client_request_token
    import capo_textract.types.feature_types
    import capo_textract.types.tag_map


class CreateAdapterRequest(TypedDict, closed=True):
    adapter_name: "capo_textract.types.adapter_name.AdapterName"
    """<p>The name to be assigned to the adapter being created.</p>"""
    client_request_token: NotRequired[
        "capo_textract.types.client_request_token.ClientRequestToken"
    ]
    """<p>Idempotent token is used to recognize the request. If the same token is used with multiple CreateAdapter requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times.</p>"""
    description: NotRequired[
        "capo_textract.types.adapter_description.AdapterDescription"
    ]
    """<p>The description to be assigned to the adapter being created.</p>"""
    feature_types: "capo_textract.types.feature_types.FeatureTypes"
    """<p>The type of feature that the adapter is being trained on. Currrenly, supported feature types are: <code>QUERIES</code> </p>"""
    auto_update: NotRequired["capo_textract.types.auto_update.AutoUpdate"]
    """<p>Controls whether or not the adapter should automatically update.</p>"""
    tags: NotRequired["capo_textract.types.tag_map.TagMap"]
    """<p>A list of tags to be added to the adapter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterName"] = value["adapter_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_textract.types.feature_types

    out["FeatureTypes"] = capo_textract.types.feature_types._serialize_aws_json_1_1(
        value["feature_types"]
    )
    if "auto_update" in value:
        import capo_textract.types.auto_update

        out["AutoUpdate"] = capo_textract.types.auto_update._serialize_aws_json_1_1(
            value["auto_update"]
        )
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateAdapterRequest) -> dict:
    out: dict = {}
    out["AdapterName"] = value["adapter_name"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_textract.types.feature_types

    out["FeatureTypes"] = capo_textract.types.feature_types._serialize_cbor(
        value["feature_types"]
    )
    if "auto_update" in value:
        import capo_textract.types.auto_update

        out["AutoUpdate"] = capo_textract.types.auto_update._serialize_cbor(
            value["auto_update"]
        )
    if "tags" in value:
        import capo_textract.types.tag_map

        out["Tags"] = capo_textract.types.tag_map._serialize_cbor(value["tags"])
    return out
