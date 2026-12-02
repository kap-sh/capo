"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StartOpportunityBulkJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_file_format
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.client_token
    import capo_partnercentral_selling.types.file_uri


class StartOpportunityBulkJobRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    client_token: "capo_partnercentral_selling.types.client_token.ClientToken"
    """<p>A unique, case-sensitive identifier that you provide to ensure the operation completes no more than one time. If this token matches a previous request with the same parameters, the operation returns the <code>JobId</code> of the original job. If you reuse the token with different parameters, the request fails with a <code>ConflictException</code>.</p>"""
    file_uri: "capo_partnercentral_selling.types.file_uri.FileUri"
    """<p>Specifies the location of the CSV file that contains the opportunities to create or update. Use one of the following:</p> <ul> <li> <p>An <code>s3://</code> URI of a file that you uploaded to Partner Central for your account. You can add only the <code>versionId</code> query parameter.</p> </li> <li> <p>An <code>https://</code> presigned Amazon S3 URL</p> </li> </ul> <p>The file must be a plain-text CSV file no larger than 100 MB.</p>"""
    file_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat"
    """<p>Specifies the format of the input file. The only supported value is <code>CSV</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartOpportunityBulkJobRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["ClientToken"] = value["client_token"]
    out["FileURI"] = value["file_uri"]
    import capo_partnercentral_selling.types.bulk_file_format

    out["FileFormat"] = (
        capo_partnercentral_selling.types.bulk_file_format.serialize_aws_json_1_0(
            value["file_format"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> StartOpportunityBulkJobRequest:
    out: StartOpportunityBulkJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    else:
        out["client_token"] = ""
    if data.get("FileURI") is not None:
        out["file_uri"] = data["FileURI"]
    else:
        out["file_uri"] = ""
    if data.get("FileFormat") is not None:
        import capo_partnercentral_selling.types.bulk_file_format

        out["file_format"] = (
            capo_partnercentral_selling.types.bulk_file_format.deserialize_aws_json_1_0(
                data["FileFormat"]
            )
        )
    else:
        import typing

        out["file_format"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat", ""
        )
    return out


def redact_sensitive(value: StartOpportunityBulkJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_uri" in value:
        out["file_uri"] = "*** Sensitive Data Redacted ***"
    return out
