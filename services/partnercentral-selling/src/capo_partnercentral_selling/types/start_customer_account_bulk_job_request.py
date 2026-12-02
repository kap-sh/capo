"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StartCustomerAccountBulkJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.file_uri


class StartCustomerAccountBulkJobRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    client_token: "capo_partnercentral_selling.types.client_token.ClientToken"
    """<p>Specifies a unique, case-sensitive identifier that you provide to make the request idempotent. If you retry a request with the same token, the operation returns the original job instead of starting another one.</p>"""
    file_uri: "capo_partnercentral_selling.types.file_uri.FileUri"
    """<p>Specifies the location of the file that contains the customer accounts to create.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartCustomerAccountBulkJobRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["ClientToken"] = value["client_token"]
    out["FileUri"] = value["file_uri"]
    return out


def deserialize_aws_json_1_0(data: dict) -> StartCustomerAccountBulkJobRequest:
    out: StartCustomerAccountBulkJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    else:
        out["client_token"] = ""
    if data.get("FileUri") is not None:
        out["file_uri"] = data["FileUri"]
    else:
        out["file_uri"] = ""
    return out


def redact_sensitive(value: StartCustomerAccountBulkJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_uri" in value:
        out["file_uri"] = "*** Sensitive Data Redacted ***"
    return out
