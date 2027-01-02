"""Generated from Smithy shape ``com.amazonaws.kendra#DescribeThesaurusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.description
    import capo_kendra.types.error_message
    import capo_kendra.types.index_id
    import capo_kendra.types.long
    import capo_kendra.types.role_arn
    import capo_kendra.types.s3_path
    import capo_kendra.types.thesaurus_id
    import capo_kendra.types.thesaurus_name
    import capo_kendra.types.thesaurus_status
    import capo_kendra.types.timestamp


class DescribeThesaurusResponse(TypedDict, closed=True):
    id: NotRequired["capo_kendra.types.thesaurus_id.ThesaurusId"]
    """<p>The identifier of the thesaurus.</p>"""
    index_id: NotRequired["capo_kendra.types.index_id.IndexId"]
    """<p>The identifier of the index for the thesaurus.</p>"""
    name: NotRequired["capo_kendra.types.thesaurus_name.ThesaurusName"]
    """<p>The thesaurus name.</p>"""
    description: NotRequired["capo_kendra.types.description.Description"]
    """<p>The thesaurus description.</p>"""
    status: NotRequired["capo_kendra.types.thesaurus_status.ThesaurusStatus"]
    """<p>The current status of the thesaurus. When the value is <code>ACTIVE</code>, queries are able to use the thesaurus. If the <code>Status</code> field value is <code>FAILED</code>, the <code>ErrorMessage</code> field provides more information. </p> <p>If the status is <code>ACTIVE_BUT_UPDATE_FAILED</code>, it means that Amazon Kendra could not ingest the new thesaurus file. The old thesaurus file is still active. </p>"""
    error_message: NotRequired["capo_kendra.types.error_message.ErrorMessage"]
    """<p>When the <code>Status</code> field value is <code>FAILED</code>, the <code>ErrorMessage</code> field provides more information. </p>"""
    created_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the thesaurus was created.</p>"""
    updated_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the thesaurus was last updated.</p>"""
    role_arn: NotRequired["capo_kendra.types.role_arn.RoleArn"]
    """<p>An IAM role that gives Amazon Kendra permissions to access thesaurus file specified in <code>SourceS3Path</code>. </p>"""
    source_s3_path: NotRequired["capo_kendra.types.s3_path.S3Path"]
    file_size_bytes: NotRequired["capo_kendra.types.long.Long"]
    """<p>The size of the thesaurus file in bytes.</p>"""
    term_count: NotRequired["capo_kendra.types.long.Long"]
    """<p>The number of unique terms in the thesaurus file. For example, the synonyms <code>a,b,c</code> and <code>a=>d</code>, the term count would be 4. </p>"""
    synonym_rule_count: NotRequired["capo_kendra.types.long.Long"]
    """<p>The number of synonym rules in the thesaurus file.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeThesaurusResponse:
    out: DescribeThesaurusResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("IndexId") is not None:
        out["index_id"] = data["IndexId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_kendra.types.thesaurus_status

        out["status"] = capo_kendra.types.thesaurus_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("CreatedAt") is not None:
        import capo_kendra.types.timestamp

        out["created_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_kendra.types.timestamp

        out["updated_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("SourceS3Path") is not None:
        import capo_kendra.types.s3_path

        out["source_s3_path"] = capo_kendra.types.s3_path._deserialize_aws_json_1_1(
            data["SourceS3Path"]
        )
    if data.get("FileSizeBytes") is not None:
        out["file_size_bytes"] = data["FileSizeBytes"]
    if data.get("TermCount") is not None:
        out["term_count"] = data["TermCount"]
    if data.get("SynonymRuleCount") is not None:
        out["synonym_rule_count"] = data["SynonymRuleCount"]
    return out
