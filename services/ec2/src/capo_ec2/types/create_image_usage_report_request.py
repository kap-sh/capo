"""Generated from Smithy shape ``com.amazonaws.ec2#CreateImageUsageReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.create_image_usage_report_client_token
    import capo_ec2.types.image_id
    import capo_ec2.types.image_usage_report_user_id_string_list
    import capo_ec2.types.image_usage_resource_type_request_list
    import capo_ec2.types.tag_specification_list


class CreateImageUsageReportRequest(TypedDict, closed=True):
    image_id: NotRequired["capo_ec2.types.image_id.ImageId"]
    """<p>The ID of the image to report on.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    resource_types: NotRequired[
        "capo_ec2.types.image_usage_resource_type_request_list.ImageUsageResourceTypeRequestList"
    ]
    """<p>The resource types to include in the report.</p>"""
    account_ids: NotRequired[
        "capo_ec2.types.image_usage_report_user_id_string_list.ImageUsageReportUserIdStringList"
    ]
    """<p>The Amazon Web Services account IDs to include in the report. To include all accounts, omit this parameter.</p>"""
    client_token: NotRequired[
        "capo_ec2.types.create_image_usage_report_client_token.CreateImageUsageReportClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure idempotency of the request.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to apply to the report on creation. The <code>ResourceType</code> must be set to <code>image-usage-report</code>; any other value will cause the report creation to fail.</p> <p>To tag a report after it has been created, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html">CreateTags</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateImageUsageReportRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "image_id" in value:
        pairs.append((f"{key_prefix}ImageId", str(value["image_id"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "resource_types" in value:
        import capo_ec2.types.image_usage_resource_type_request_list

        capo_ec2.types.image_usage_resource_type_request_list._serialize_ec2_query(
            value["resource_types"], pairs, f"{key_prefix}ResourceType"
        )
    if "account_ids" in value:
        import capo_ec2.types.image_usage_report_user_id_string_list

        capo_ec2.types.image_usage_report_user_id_string_list._serialize_ec2_query(
            value["account_ids"], pairs, f"{key_prefix}AccountId"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
