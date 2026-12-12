"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#StartBusinessPlanAttachmentImportTaskRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.file_url


class StartBusinessPlanAttachmentImportTaskRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    file_url: "capo_partnercentral_account.types.file_url.FileUrl"
    """<p>The HTTPS URL of the file to attach. AWS Partner Central must be able to download the file from this URL without credentials, for example from a presigned Amazon S3 URL. Responses don't include this value.</p> <p>The file must be a PDF, Word (.docx), Excel (.xlsx), PowerPoint (.pptx), PNG, JPEG, or CSV file, and it can be up to 25 MB. The file's content, not its extension, determines its type. The file name of the attachment is the last segment of the URL path.</p>"""
    plan_item_id: NotRequired[
        "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
    ]
    """<p>The ID of the business plan item that the attachment relates to. If you don't provide it, the attachment relates to the whole plan.</p>"""
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartBusinessPlanAttachmentImportTaskRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["PlanIdentifier"] = value["plan_identifier"]
    out["FileUrl"] = value["file_url"]
    if "plan_item_id" in value:
        out["PlanItemId"] = value["plan_item_id"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> StartBusinessPlanAttachmentImportTaskRequest:
    out: StartBusinessPlanAttachmentImportTaskRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("PlanIdentifier") is not None:
        out["plan_identifier"] = data["PlanIdentifier"]
    else:
        out["plan_identifier"] = ""
    if data.get("FileUrl") is not None:
        out["file_url"] = data["FileUrl"]
    else:
        out["file_url"] = ""
    if data.get("PlanItemId") is not None:
        out["plan_item_id"] = data["PlanItemId"]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out


def redact_sensitive(
    value: StartBusinessPlanAttachmentImportTaskRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_url" in value:
        out["file_url"] = "*** Sensitive Data Redacted ***"
    return out
