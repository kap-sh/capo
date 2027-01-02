"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#Repository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.code_commit_repository
    import capo_codeguru_reviewer.types.s3_repository
    import capo_codeguru_reviewer.types.third_party_source_repository


class Repository(TypedDict, closed=True):
    code_commit: NotRequired[
        "capo_codeguru_reviewer.types.code_commit_repository.CodeCommitRepository"
    ]
    """<p>Information about an Amazon Web Services CodeCommit repository.</p>"""
    bitbucket: NotRequired[
        "capo_codeguru_reviewer.types.third_party_source_repository.ThirdPartySourceRepository"
    ]
    """<p> Information about a Bitbucket repository. </p>"""
    git_hub_enterprise_server: NotRequired[
        "capo_codeguru_reviewer.types.third_party_source_repository.ThirdPartySourceRepository"
    ]
    """<p>Information about a GitHub Enterprise Server repository.</p>"""
    s3_bucket: NotRequired["capo_codeguru_reviewer.types.s3_repository.S3Repository"]


# --- restJson1 ser/de ---
def _serialize_json(value: Repository) -> dict:
    out: dict = {}
    if "code_commit" in value:
        import capo_codeguru_reviewer.types.code_commit_repository

        out["CodeCommit"] = (
            capo_codeguru_reviewer.types.code_commit_repository._serialize_json(
                value["code_commit"]
            )
        )
    if "bitbucket" in value:
        import capo_codeguru_reviewer.types.third_party_source_repository

        out["Bitbucket"] = (
            capo_codeguru_reviewer.types.third_party_source_repository._serialize_json(
                value["bitbucket"]
            )
        )
    if "git_hub_enterprise_server" in value:
        import capo_codeguru_reviewer.types.third_party_source_repository

        out["GitHubEnterpriseServer"] = (
            capo_codeguru_reviewer.types.third_party_source_repository._serialize_json(
                value["git_hub_enterprise_server"]
            )
        )
    if "s3_bucket" in value:
        import capo_codeguru_reviewer.types.s3_repository

        out["S3Bucket"] = capo_codeguru_reviewer.types.s3_repository._serialize_json(
            value["s3_bucket"]
        )
    return out
