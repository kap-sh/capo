"""Generated from Smithy shape ``com.amazonaws.athena#AclConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.s3_acl_option


class AclConfiguration(TypedDict, closed=True):
    s3_acl_option: "capo_athena.types.s3_acl_option.S3AclOption"
    """<p>The Amazon S3 canned ACL that Athena should specify when storing query results, including data files inserted by Athena as the result of statements like CTAS or INSERT INTO. Currently the only supported canned ACL is <code>BUCKET_OWNER_FULL_CONTROL</code>. If a query runs in a workgroup and the workgroup overrides client-side settings, then the Amazon S3 canned ACL specified in the workgroup's settings is used for all queries that run in the workgroup. For more information about Amazon S3 canned ACLs, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#canned-acl">Canned ACL</a> in the <i>Amazon S3 User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AclConfiguration) -> dict:
    out: dict = {}
    import capo_athena.types.s3_acl_option

    out["S3AclOption"] = capo_athena.types.s3_acl_option._serialize_json(
        value["s3_acl_option"]
    )
    return out


def _deserialize_json(data: dict) -> AclConfiguration:
    out: AclConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3AclOption") is not None:
        import capo_athena.types.s3_acl_option

        out["s3_acl_option"] = capo_athena.types.s3_acl_option._deserialize_json(
            data["S3AclOption"]
        )
    else:
        import typing

        out["s3_acl_option"] = typing.cast(
            "capo_athena.types.s3_acl_option.S3AclOption", ""
        )
    return out
